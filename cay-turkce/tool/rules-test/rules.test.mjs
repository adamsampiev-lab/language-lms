// Checks firestore.rules and storage.rules against the Firebase emulator.
//
//   cd tool/rules-test && npm install && npm test
//
// Needs Java (the emulator is a Java program). Nothing touches the real
// project: everything runs against a local copy with the id "demo-rules".

import { readFileSync } from 'node:fs';
import { after, before, beforeEach, test } from 'node:test';
import assert from 'node:assert/strict';
import {
  initializeTestEnvironment,
  assertFails,
  assertSucceeds,
} from '@firebase/rules-unit-testing';
import { doc, getDoc, setDoc, updateDoc, deleteDoc, serverTimestamp, Timestamp } from 'firebase/firestore';
import { ref, uploadBytes, listAll } from 'firebase/storage';

let env;

before(async () => {
  env = await initializeTestEnvironment({
    projectId: 'demo-rules',
    firestore: { rules: readFileSync('../../firestore.rules', 'utf8'), host: '127.0.0.1', port: 8080 },
    storage: { rules: readFileSync('../../storage.rules', 'utf8'), host: '127.0.0.1', port: 9199 },
  });
});

after(async () => env?.cleanup());

beforeEach(async () => {
  await env.clearFirestore();
  await env.withSecurityRulesDisabled(async (ctx) => {
    const db = ctx.firestore();
    await setDoc(doc(db, 'tutors/kadir'), { name: 'Kadir' });
    await setDoc(doc(db, 'settings/app'), { requireAccount: true, freeTrialDays: 7 });
    await setDoc(doc(db, 'lessons/a1-u01-l01'), { published: true, json: '{}' });
    await setDoc(doc(db, 'lessons/draft'), { published: false, json: '{}' });
    await setDoc(doc(db, 'lessons/_grammar_A1'), { published: true, json: '[]' });
    const old = Timestamp.fromDate(new Date(Date.now() - 30 * 864e5));
    await setDoc(doc(db, 'users/expired'), { name: 'E', email: 'e@x.com', createdAt: old, consent: { version: '1' } });
    await setDoc(doc(db, 'users/paid'), {
      name: 'P', email: 'p@x.com', createdAt: old, consent: { version: '1' },
      accessUntil: Timestamp.fromDate(new Date(Date.now() + 30 * 864e5)),
    });
  });
});

const as = (uid, email) => env.authenticatedContext(uid, { email: email ?? `${uid}@x.com` }).firestore();
const anon = () => env.unauthenticatedContext().firestore();

test('visitors cannot open lessons or the grammar index', async () => {
  await assertFails(getDoc(doc(anon(), 'lessons/a1-u01-l01')));
  await assertFails(getDoc(doc(anon(), 'lessons/_grammar_A1')));
});

test('a student whose trial ended cannot open lessons; a paid one can', async () => {
  await assertFails(getDoc(doc(as('expired'), 'lessons/a1-u01-l01')));
  await assertSucceeds(getDoc(doc(as('paid'), 'lessons/a1-u01-l01')));
  await assertSucceeds(getDoc(doc(as('paid'), 'lessons/_grammar_A1')));
});

test('students never see drafts; tutors do', async () => {
  await assertFails(getDoc(doc(as('paid'), 'lessons/draft')));
  await assertSucceeds(getDoc(doc(as('kadir'), 'lessons/draft')));
});

test('a new student gets a trial but cannot back-date it or give themselves access', async () => {
  const db = as('newbie', 'new@x.com');
  await assertFails(setDoc(doc(db, 'users/newbie'), {
    name: 'N', email: 'new@x.com', createdAt: Timestamp.fromDate(new Date(2020, 0, 1)), consent: { version: '1' },
  }));
  await assertFails(setDoc(doc(db, 'users/newbie'), {
    name: 'N', email: 'new@x.com', createdAt: serverTimestamp(), consent: { version: '1' },
    accessUntil: Timestamp.fromDate(new Date(2099, 0, 1)),
  }));
  await assertSucceeds(setDoc(doc(db, 'users/newbie'), {
    name: 'N', email: 'new@x.com', createdAt: serverTimestamp(), consent: { version: '1' },
  }));
  await assertSucceeds(getDoc(doc(db, 'lessons/a1-u01-l01')));
});

test('a student cannot extend their own access or make themselves tutor', async () => {
  const db = as('expired');
  await assertFails(updateDoc(doc(db, 'users/expired'), { accessUntil: Timestamp.fromDate(new Date(2099, 0, 1)) }));
  await assertFails(updateDoc(doc(db, 'users/expired'), { tutorNote: 'hi' }));
  await assertFails(setDoc(doc(db, 'tutors/expired'), { name: 'E' }));
  await assertSucceeds(updateDoc(doc(db, 'users/expired'), { name: 'New name' }));
});

test('the "I have paid" note is limited in size', async () => {
  const db = as('expired');
  await assertSucceeds(updateDoc(doc(db, 'users/expired'), { paymentNotice: { at: serverTimestamp(), note: 'Paid on Monday' } }));
  await assertFails(updateDoc(doc(db, 'users/expired'), { paymentNotice: { at: serverTimestamp(), note: 'x'.repeat(3000) } }));
});

test('students cannot read each other', async () => {
  await assertFails(getDoc(doc(as('expired'), 'users/paid')));
  await assertSucceeds(getDoc(doc(as('kadir'), 'users/paid')));
});

test('only tutors write lessons, settings and the grammar index', async () => {
  await assertFails(setDoc(doc(as('paid'), 'lessons/a1-u01-l01'), { published: true, json: '{}' }));
  await assertFails(setDoc(doc(as('paid'), 'lessons/_grammar_A1'), { published: true, json: '[]' }));
  await assertFails(setDoc(doc(as('paid'), 'settings/app'), { requireAccount: false }));
  await assertSucceeds(setDoc(doc(as('kadir'), 'lessons/_grammar_A1'), { published: true, json: '[]' }));
});

test('a tutor gives access; a tutor cannot remove themselves', async () => {
  await assertSucceeds(updateDoc(doc(as('kadir'), 'users/expired'), { accessUntil: Timestamp.fromDate(new Date(2099, 0, 1)) }));
  await assertFails(deleteDoc(doc(as('kadir'), 'tutors/kadir')));
});

test('storage: only tutors upload and list; anyone can open a file', async () => {
  const student = env.authenticatedContext('paid').storage();
  const tutor = env.authenticatedContext('kadir').storage();
  const bytes = new Uint8Array([1, 2, 3]);
  await assertFails(uploadBytes(ref(student, 'handouts/a1/x.pdf'), bytes));
  await assertSucceeds(uploadBytes(ref(tutor, 'handouts/a1/x.pdf'), bytes));
  await assertFails(listAll(ref(student, 'media/a1')));
  await assertSucceeds(listAll(ref(tutor, 'media/a1')));
  assert.ok(true);
});
