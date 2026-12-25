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
import {
  doc, getDoc, getDocs, setDoc, updateDoc, deleteDoc, collection, query, where, serverTimestamp, Timestamp, deleteField,
} from 'firebase/firestore';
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
    await setDoc(doc(db, 'tutors/leyla'), { name: 'Leyla' });
    await setDoc(doc(db, 'admins/boss'), { addedAt: 1 });
    await setDoc(doc(db, 'settings/app'), { requireAccount: true, freeTrialDays: 7 });
    await setDoc(doc(db, 'lessons/a1-u01-l01'), { published: true, json: '{}' });
    await setDoc(doc(db, 'lessons/draft'), { published: false, json: '{}' });
    await setDoc(doc(db, 'lessons/_grammar_A1'), { published: true, json: '[]' });
    const old = Timestamp.fromDate(new Date(Date.now() - 30 * 864e5));
    await setDoc(doc(db, 'users/expired'), { name: 'E', email: 'e@x.com', createdAt: old, consent: { version: '1' }, tutorUid: 'kadir', groups: [] });
    await setDoc(doc(db, 'users/paid'), {
      name: 'P', email: 'p@x.com', createdAt: old, consent: { version: '1' }, tutorUid: 'kadir', groups: ['g1'],
      accessUntil: Timestamp.fromDate(new Date(Date.now() + 30 * 864e5)),
    });
    // Two more: one of the other tutor's students and one without a tutor.
    await setDoc(doc(db, 'users/leylas'), { name: 'L', email: 'l@x.com', createdAt: old, consent: { version: '1' }, tutorUid: 'leyla' });
    await setDoc(doc(db, 'users/free'), { name: 'F', email: 'f@x.com', createdAt: old, consent: { version: '1' } });
    await setDoc(doc(db, 'invites/KADIR2'), { tutorUid: 'kadir', tutorName: 'Kadir', groupId: '', groupName: '' });
    await setDoc(doc(db, 'invites/GROUP2'), { tutorUid: 'kadir', tutorName: 'Kadir', groupId: 'g1', groupName: 'Evening' });
    await setDoc(doc(db, 'invites/LEYLA2'), { tutorUid: 'leyla', tutorName: 'Leyla', groupId: '', groupName: '' });
    await setDoc(doc(db, 'groups/g1'), { tutorUid: 'kadir', name: 'Evening', invite: 'GROUP2', live: '' });
    await setDoc(doc(db, 'groups/g2'), { tutorUid: 'leyla', name: 'Morning', invite: '', live: '' });
    for (const s of ['paid', 'leylas']) {
      const t = s === 'paid' ? 'kadir' : 'leyla';
      await setDoc(doc(db, `progress/${s}`), { done: ['a1-u01-l01#0'], last: 'a1-u01-l01' });
      await setDoc(doc(db, `assignments/${s}`), { tutorUid: t, studentUid: s, title: 'T', items: ['x'], note: '' });
      await setDoc(doc(db, `submissions/${s}`), { tutorUid: t, studentUid: s, title: 'T', items: [], written: '', status: 'new' });
    }
    await setDoc(doc(db, 'studentNotes/paid'), { note: 'Shy, likes football' });
    await setDoc(doc(db, 'studentNotes/leylas'), { note: 'Leyla\'s note' });
    await setDoc(doc(db, 'tutorCards/kadir'), { name: 'Kadir', telegram: '', whatsapp: '', email: '', room: 'https://zoom.us/j/1' });
    await setDoc(doc(db, 'liveSessions/LIVE22'), { tutorUid: 'kadir', route: '/', active: true });
    await setDoc(doc(db, 'liveSessions/ENDED2'), { tutorUid: 'kadir', route: '/', active: false });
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

test('a tutor gives access to their own student only', async () => {
  await assertSucceeds(updateDoc(doc(as('kadir'), 'users/expired'), { accessUntil: Timestamp.fromDate(new Date(2099, 0, 1)) }));
  await assertFails(updateDoc(doc(as('kadir'), 'users/leylas'), { accessUntil: Timestamp.fromDate(new Date(2099, 0, 1)) }));
  await assertFails(updateDoc(doc(as('kadir'), 'users/free'), { tutorNote: 'hi' }));
  await assertFails(updateDoc(doc(as('kadir'), 'users/paid'), { name: 'Changed' }));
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

// ---------------------------------------------------------------- tutoring

const list = (db, name, ...filters) => getDocs(query(collection(db, name), ...filters.map(([k, v]) => where(k, '==', v))));

test('a tutor sees only their own students; the admin sees everyone', async () => {
  const kadir = as('kadir');
  const mine = await assertSucceeds(list(kadir, 'users', ['tutorUid', 'kadir']));
  assert.deepEqual(mine.docs.map((d) => d.id).sort(), ['expired', 'paid']);
  await assertFails(list(kadir, 'users'));
  await assertFails(list(kadir, 'users', ['tutorUid', 'leyla']));
  await assertFails(getDoc(doc(kadir, 'users/leylas')));
  await assertFails(getDoc(doc(kadir, 'users/free')));
  assert.equal((await assertSucceeds(list(as('boss'), 'users'))).size, 4);
  await assertSucceeds(getDoc(doc(as('boss'), 'users/free')));
  await assertFails(list(as('paid'), 'users'));
  await assertFails(list(as('paid'), 'users', ['tutorUid', 'kadir']));
});

test('progress, tasks and homework of other tutors\' students stay closed', async () => {
  const kadir = as('kadir');
  for (const c of ['progress', 'assignments', 'submissions']) {
    await assertSucceeds(getDoc(doc(kadir, `${c}/paid`)));
    await assertFails(getDoc(doc(kadir, `${c}/leylas`)));
    await assertSucceeds(getDoc(doc(as('paid'), `${c}/paid`)));
    await assertFails(getDoc(doc(as('paid'), `${c}/leylas`)));
    await assertSucceeds(getDoc(doc(as('boss'), `${c}/leylas`)));
  }
  for (const c of ['assignments', 'submissions']) {
    await assertSucceeds(list(kadir, c, ['tutorUid', 'kadir']));
    await assertSucceeds(list(kadir, c, ['tutorUid', 'kadir'], ['studentUid', 'paid']));
    await assertFails(list(kadir, c, ['studentUid', 'leylas']));
    await assertFails(list(kadir, c));
    await assertSucceeds(list(as('paid'), c, ['studentUid', 'paid']));
  }
  await assertFails(setDoc(doc(as('paid'), 'progress/leylas'), { done: [], last: '' }));
  await assertSucceeds(setDoc(doc(as('paid'), 'progress/paid'), { done: ['a#1'], last: 'a', updatedAt: serverTimestamp() }));
});

test('lists of tutors and admins are for the admin only', async () => {
  await assertFails(list(as('kadir'), 'tutors'));
  await assertFails(getDoc(doc(as('kadir'), 'tutors/leyla')));
  await assertFails(getDoc(doc(as('paid'), 'tutors/kadir')));
  await assertSucceeds(getDoc(doc(as('kadir'), 'tutors/kadir')));
  await assertSucceeds(list(as('boss'), 'tutors'));
  await assertFails(list(as('boss'), 'admins'));
  await assertFails(getDoc(doc(as('kadir'), 'admins/boss')));
  await assertFails(setDoc(doc(as('kadir'), 'admins/kadir'), { x: 1 }));
  await assertFails(setDoc(doc(as('boss'), 'admins/kadir'), { x: 1 }));
});

test('only the admin makes and removes tutors; anyone can ask', async () => {
  await assertSucceeds(updateDoc(doc(as('free'), 'users/free'), { tutorRequest: true }));
  await assertFails(setDoc(doc(as('kadir'), 'tutors/free'), { name: 'F', email: 'f@x.com' }));
  await assertFails(deleteDoc(doc(as('kadir'), 'tutors/leyla')));
  await assertFails(list(as('kadir'), 'users', ['tutorRequest', true]));
  await assertSucceeds(list(as('boss'), 'users', ['tutorRequest', true]));
  await assertSucceeds(setDoc(doc(as('boss'), 'tutors/free'), { name: 'F', email: 'f@x.com', addedAt: serverTimestamp() }));
  await assertSucceeds(updateDoc(doc(as('boss'), 'users/free'), { tutorRequest: false }));
  await assertSucceeds(deleteDoc(doc(as('boss'), 'tutors/free')));
});

test('the admin moves a student; a tutor cannot take one', async () => {
  await assertFails(updateDoc(doc(as('kadir'), 'users/free'), { tutorUid: 'kadir' }));
  await assertFails(updateDoc(doc(as('kadir'), 'users/paid'), { tutorUid: 'leyla' }));
  await assertSucceeds(updateDoc(doc(as('boss'), 'users/paid'), { tutorUid: 'leyla', groups: [] }));
  await assertFails(getDoc(doc(as('kadir'), 'users/paid')));
  await assertSucceeds(getDoc(doc(as('leyla'), 'users/paid')));
});

test('invites: anyone opens one by its code; only its tutor lists and makes them', async () => {
  await assertSucceeds(getDoc(doc(anon(), 'invites/KADIR2')));
  await assertFails(list(anon(), 'invites'));
  await assertFails(list(as('kadir'), 'invites'));
  await assertSucceeds(list(as('kadir'), 'invites', ['tutorUid', 'kadir'], ['groupId', '']));
  const inv = (tutorUid) => ({ tutorUid, tutorName: 'K', groupId: '', groupName: '', at: serverTimestamp() });
  await assertSucceeds(setDoc(doc(as('kadir'), 'invites/NEW234'), inv('kadir')));
  await assertFails(setDoc(doc(as('kadir'), 'invites/NEW235'), inv('leyla')));
  await assertFails(setDoc(doc(as('paid'), 'invites/NEW236'), inv('paid')));
  await assertFails(updateDoc(doc(as('kadir'), 'invites/LEYLA2'), { tutorName: 'K' }));
  await assertFails(deleteDoc(doc(as('kadir'), 'invites/LEYLA2')));
});

test('a student enrols only with the tutor and group of an invitation', async () => {
  const me = doc(as('free'), 'users/free');
  await assertFails(updateDoc(me, { tutorUid: 'kadir' }));
  await assertFails(updateDoc(me, { tutorUid: 'kadir', invite: 'NOPE22', groups: [] }));
  await assertFails(updateDoc(me, { tutorUid: 'kadir', invite: 'LEYLA2', groups: [] }));
  await assertFails(updateDoc(me, { tutorUid: 'kadir', invite: 'KADIR2', groups: ['g1'] }));
  await assertFails(updateDoc(me, { tutorUid: 'kadir', invite: 'KADIR2', groups: [], accessUntil: Timestamp.fromDate(new Date(2099, 0, 1)) }));
  await assertSucceeds(updateDoc(me, { tutorUid: 'kadir', invite: 'KADIR2', groups: [] }));
  await assertSucceeds(updateDoc(me, { tutorUid: 'kadir', invite: 'GROUP2', groups: ['g1'] }));
  await assertFails(updateDoc(me, { groups: ['g1', 'g2'] }));
  // A new tutor: the old tutor's groups can't be kept.
  await assertFails(updateDoc(me, { tutorUid: 'leyla', invite: 'LEYLA2', groups: ['g1'] }));
  await assertSucceeds(updateDoc(me, { tutorUid: 'leyla', invite: 'LEYLA2', groups: [] }));
});

test('groups: the tutor manages their own; members open theirs', async () => {
  const kadir = as('kadir');
  await assertSucceeds(list(kadir, 'groups', ['tutorUid', 'kadir']));
  await assertFails(list(kadir, 'groups'));
  await assertFails(getDoc(doc(kadir, 'groups/g2')));
  await assertSucceeds(setDoc(doc(kadir, 'groups/g3'), { tutorUid: 'kadir', name: 'New', invite: 'X', live: '', at: serverTimestamp() }));
  await assertFails(setDoc(doc(kadir, 'groups/g4'), { tutorUid: 'leyla', name: 'New', invite: 'X', live: '' }));
  await assertSucceeds(updateDoc(doc(kadir, 'groups/g1'), { live: 'LIVE22', liveAt: serverTimestamp() }));
  await assertFails(updateDoc(doc(kadir, 'groups/g2'), { name: 'Mine' }));
  await assertFails(deleteDoc(doc(kadir, 'groups/g2')));
  await assertSucceeds(getDoc(doc(as('paid'), 'groups/g1')));
  await assertFails(getDoc(doc(as('expired'), 'groups/g1')));
  await assertFails(updateDoc(doc(as('paid'), 'groups/g1'), { name: 'Ours' }));
  await assertSucceeds(updateDoc(doc(kadir, 'users/expired'), { groups: ['g1'] }));
  await assertFails(updateDoc(doc(kadir, 'users/leylas'), { groups: ['g1'] }));
});

test('tasks: a tutor gives them to their own students only', async () => {
  const task = (tutorUid, studentUid) => ({
    tutorUid, tutorName: 'K', studentUid, studentName: 'S', lesson: 'a1-u01-l01', section: 3,
    title: 'Homework', items: ['Write'], note: '', createdAt: serverTimestamp(),
  });
  await assertSucceeds(setDoc(doc(as('kadir'), 'assignments/n1'), task('kadir', 'paid')));
  await assertFails(setDoc(doc(as('kadir'), 'assignments/n2'), task('kadir', 'leylas')));
  await assertFails(setDoc(doc(as('kadir'), 'assignments/n3'), task('leyla', 'leylas')));
  await assertFails(setDoc(doc(as('paid'), 'assignments/n4'), task('paid', 'paid')));
  await assertFails(deleteDoc(doc(as('kadir'), 'assignments/leylas')));
  await assertSucceeds(deleteDoc(doc(as('kadir'), 'assignments/n1')));
});

test('homework: sent to the own tutor, checked by that tutor', async () => {
  const work = (extra) => ({
    tutorUid: 'kadir', studentUid: 'paid', studentName: 'P', lesson: 'a1-u01-l01', section: 3, title: 'Homework',
    items: [{ text: 'Write', done: true, note: '' }], written: 'Merhaba', at: serverTimestamp(), status: 'new', ...extra,
  });
  const paid = as('paid');
  await assertSucceeds(setDoc(doc(paid, 'submissions/w1'), work()));
  await assertFails(setDoc(doc(paid, 'submissions/w2'), work({ tutorUid: 'leyla' })));
  await assertFails(setDoc(doc(paid, 'submissions/w3'), work({ studentUid: 'expired' })));
  await assertFails(setDoc(doc(paid, 'submissions/w4'), work({ status: 'checked' })));
  await assertFails(setDoc(doc(paid, 'submissions/w5'), work({ grade: '5' })));
  await assertFails(setDoc(doc(as('free'), 'submissions/w6'), work({ studentUid: 'free', tutorUid: '' })));
  const check = { status: 'checked', comment: 'Güzel', grade: '5', checkedAt: serverTimestamp() };
  await assertFails(updateDoc(doc(paid, 'submissions/w1'), check));
  await assertFails(updateDoc(doc(as('leyla'), 'submissions/w1'), check));
  await assertFails(updateDoc(doc(as('kadir'), 'submissions/w1'), { ...check, written: 'Changed' }));
  await assertSucceeds(updateDoc(doc(as('kadir'), 'submissions/w1'), check));
});

test('a tutor\'s contacts and room are for their own students', async () => {
  await assertSucceeds(getDoc(doc(as('paid'), 'tutorCards/kadir')));
  await assertFails(getDoc(doc(as('leylas'), 'tutorCards/kadir')));
  await assertFails(getDoc(doc(anon(), 'tutorCards/kadir')));
  const card = { name: 'K', telegram: '', whatsapp: '', email: '', room: 'https://meet.google.com/abc' };
  await assertSucceeds(setDoc(doc(as('kadir'), 'tutorCards/kadir'), card));
  await assertFails(setDoc(doc(as('kadir'), 'tutorCards/leyla'), card));
  await assertFails(setDoc(doc(as('paid'), 'tutorCards/paid'), card));
});

test('live lesson: the tutor leads, participants send only actions', async () => {
  const session = (tutorUid) => ({ tutorUid, tutorName: 'K', route: '/', meetingUrl: '', active: true, updatedAt: serverTimestamp() });
  await assertSucceeds(setDoc(doc(as('kadir'), 'liveSessions/NEW222'), session('kadir')));
  await assertFails(setDoc(doc(as('paid'), 'liveSessions/NEW223'), session('paid')));
  const act = (by, t) => ({ act: { by, d: 'dev', t, l: [{ id: 'dev1', k: 'x', v: '1' }] }, updatedAt: serverTimestamp() });
  const live = (uid, code = 'LIVE22') => doc(as(uid), `liveSessions/${code}`);
  await assertSucceeds(updateDoc(live('paid'), act('paid', false)));
  await assertSucceeds(updateDoc(live('kadir'), act('kadir', true)));
  await assertFails(updateDoc(live('paid'), act('kadir', true)));
  await assertFails(updateDoc(live('paid'), act('paid', true)));
  await assertFails(updateDoc(live('paid'), { ...act('paid', false), route: '/grammar' }));
  await assertFails(updateDoc(live('paid'), { active: false }));
  await assertFails(updateDoc(live('paid', 'ENDED2'), act('paid', false)));
  await assertFails(updateDoc(doc(anon(), 'liveSessions/LIVE22'), act('x', false)));
  await assertFails(updateDoc(live('leyla'), { route: '/grammar' }));
  await assertSucceeds(updateDoc(live('kadir'), { route: '/grammar', updatedAt: serverTimestamp() }));
  await assertFails(list(as('kadir'), 'liveSessions'));
});

test('private notes: only the student\'s tutor and the admin read and write them', async () => {
  const note = { note: 'New note', updatedAt: serverTimestamp() };
  for (const who of ['kadir', 'boss']) {
    await assertSucceeds(getDoc(doc(as(who), 'studentNotes/paid')));
    await assertSucceeds(setDoc(doc(as(who), 'studentNotes/paid'), note));
    await assertSucceeds(getDoc(doc(as(who), 'studentNotes/expired'))); // none yet
  }
  for (const db of [as('paid'), as('expired'), as('leyla'), anon()]) {
    await assertFails(getDoc(doc(db, 'studentNotes/paid')));
    await assertFails(setDoc(doc(db, 'studentNotes/paid'), note));
  }
  await assertFails(list(as('kadir'), 'studentNotes'));
  await assertFails(setDoc(doc(as('kadir'), 'studentNotes/leylas'), note));
  await assertFails(setDoc(doc(as('kadir'), 'studentNotes/paid'), { ...note, other: 1 }));
  await assertFails(setDoc(doc(as('kadir'), 'studentNotes/paid'), { note: 'x'.repeat(20001) }));
});

test('a note follows the student to a new tutor and goes with the account', async () => {
  await assertSucceeds(updateDoc(doc(as('boss'), 'users/paid'), { tutorUid: 'leyla', groups: [] }));
  await assertFails(getDoc(doc(as('kadir'), 'studentNotes/paid')));
  await assertSucceeds(getDoc(doc(as('leyla'), 'studentNotes/paid')));
  await assertFails(deleteDoc(doc(as('leylas'), 'studentNotes/paid')));
  await assertSucceeds(deleteDoc(doc(as('paid'), 'studentNotes/paid')));
  await assertSucceeds(deleteDoc(doc(as('expired'), 'studentNotes/expired'))); // never had one
  await assertSucceeds(deleteDoc(doc(as('paid'), 'users/paid')));
});

test('old notes in the profile can be moved out, not written', async () => {
  await env.withSecurityRulesDisabled((ctx) => updateDoc(doc(ctx.firestore(), 'users/paid'), { tutorNote: 'Old note' }));
  const student = doc(as('kadir'), 'users/paid');
  await assertFails(updateDoc(student, { tutorNote: 'Changed' }));
  await assertFails(updateDoc(doc(as('boss'), 'users/expired'), { tutorNote: 'New' }));
  // Other changes still work while an old note is there.
  await assertSucceeds(updateDoc(student, { accessUntil: Timestamp.fromDate(new Date(2099, 0, 1)) }));
  await assertSucceeds(updateDoc(student, { tutorNote: deleteField() }));
  await assertFails(updateDoc(student, { tutorNote: 'Back again' }));
});
