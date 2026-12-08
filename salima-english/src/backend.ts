// Thin backend layer. Hosting is not decided yet, so the app only talks to this interface.
// Today everything is stored on the device (localStorage). To use Firebase, Supabase or a Russian-hosted
// server later, write another class with the same methods and swap it at the bottom of this file.

import type { Submission } from './homework';

export type Kind = 'kids' | 'adults';
export type Plan = 'one' | 'group' | 'self';

export interface Student {
  id: string;
  name: string;
  kind: Kind;
  plan: Plan;
  access: boolean; // tutor switches access on/off (manual payment model)
  paid: boolean; // tutor confirms payments by hand
}

export interface LiveClass {
  id: string;
  date: string; // YYYY-MM-DD
  time: string; // HH:MM
  kind: 'one' | 'group';
  who: string;
  lesson: string; // "section/level/unit/class", e.g. kids/a1/1/1 ("" = not chosen)
  lessonTitle: string;
  link: string; // Zoom / Google Meet
  code: string; // students join the live view with this code
}

export interface Backend {
  /** Class ids the student has marked as done. */
  getDone(): Promise<Set<string>>;
  markDone(classId: string, done: boolean): Promise<void>;
  // ---- tutor area ----
  listStudents(): Promise<Student[]>;
  saveStudent(s: Student): Promise<void>;
  deleteStudent(id: string): Promise<void>;
  listLive(): Promise<LiveClass[]>;
  saveLive(c: LiveClass): Promise<void>;
  deleteLive(id: string): Promise<void>;
  // ---- homework ----
  listSubmissions(): Promise<Submission[]>;
  saveSubmission(s: Submission): Promise<void>;
  deleteSubmission(id: string): Promise<void>;
  /** Demo only: put the sample data back. */
  resetDemo(): Promise<void>;
}

const uid = () => Math.random().toString(36).slice(2, 10);
export const newId = uid;
export const newCode = () => {
  const letters = 'ABCDEFGHJKLMNPQRSTUVWXYZ';
  const digits = '23456789';
  const pick = (s: string) => s[Math.floor(Math.random() * s.length)];
  return pick(letters) + pick(letters) + pick(digits) + pick(digits) + pick(letters) + pick(digits);
};

const iso = (d: Date) => d.toISOString().slice(0, 10);
const plusDays = (n: number) => iso(new Date(Date.now() + n * 86400000));

function seed() {
  const students: Student[] = [
    { id: 's1', name: 'Amina', kind: 'kids', plan: 'group', access: true, paid: true },
    { id: 's2', name: 'Ali', kind: 'kids', plan: 'group', access: true, paid: false },
    { id: 's3', name: 'Madina', kind: 'kids', plan: 'self', access: true, paid: true },
    { id: 's4', name: 'Zarina', kind: 'adults', plan: 'one', access: true, paid: true },
    { id: 's5', name: 'Ruslan', kind: 'adults', plan: 'self', access: false, paid: false },
  ];
  const live: LiveClass[] = [
    { id: 'l1', date: plusDays(1), time: '17:00', kind: 'group', who: 'Kids group (Amina, Ali)', lesson: 'kids/a1/1/1', lessonTitle: 'Kids A1 · Unit 1 · Class 1', link: 'https://meet.google.com/demo-class-link', code: 'KD4M7A' },
    { id: 'l2', date: plusDays(2), time: '10:00', kind: 'one', who: 'Zarina', lesson: 'adults/a1/1/1', lessonTitle: 'Adults A1 · Unit 1 · Class 1', link: 'https://zoom.us/j/0000000000', code: 'ZR8P3K' },
  ];
  const ago = (h: number) => new Date(Date.now() - h * 3600000).toISOString();
  const subs: Submission[] = [
    {
      id: 'h1', studentId: 's1', studentName: 'Amina', classId: 'kids-a1-u01-c01', classTitle: 'Hello, friends!',
      task: 'Say hello to three people at home in English. Tell us who they were.',
      text: 'I said hello to Mum, Dad and my brother. Mum said "Hello, Amina!"', photos: [], sentAt: ago(3), status: 'sent',
    },
    {
      id: 'h2', studentId: 's4', studentName: 'Zarina', classId: 'adults-a1-u01-c04', classTitle: 'Putting it together',
      task: 'Write 5 sentences about yourself.',
      text: 'My name is Zarina. I am from Nazran. I am a teacher. I like tea and books. I am happy to meet you.', photos: [], sentAt: ago(30),
      status: 'reviewed', stars: 5, comment: 'Very good, Zarina! Clear sentences and correct grammar. Next time add one sentence about your family.', reviewedAt: ago(20),
    },
  ];
  return { students, live, subs };
}

class LocalBackend implements Backend {
  private read<T>(key: string, fallback: () => T): T {
    try {
      const raw = localStorage.getItem(key);
      if (raw) return JSON.parse(raw) as T;
    } catch {
      /* fall through to the sample data */
    }
    const v = fallback();
    localStorage.setItem(key, JSON.stringify(v));
    return v;
  }
  private write(key: string, v: unknown) {
    // Throws if the device storage is full (many photos); callers show a friendly message.
    localStorage.setItem(key, JSON.stringify(v));
  }

  async getDone() {
    return new Set<string>(this.read<string[]>('salima.done', () => []));
  }
  async markDone(classId: string, done: boolean) {
    const set = await this.getDone();
    if (done) set.add(classId);
    else set.delete(classId);
    this.write('salima.done', [...set]);
  }

  async listStudents() {
    return this.read<Student[]>('salima.students', () => seed().students);
  }
  async saveStudent(s: Student) {
    const all = await this.listStudents();
    const i = all.findIndex((x) => x.id === s.id);
    if (i >= 0) all[i] = s;
    else all.push(s);
    this.write('salima.students', all);
  }
  async deleteStudent(id: string) {
    this.write('salima.students', (await this.listStudents()).filter((x) => x.id !== id));
  }

  async listLive() {
    return this.read<LiveClass[]>('salima.live', () => seed().live);
  }
  async saveLive(c: LiveClass) {
    const all = await this.listLive();
    const i = all.findIndex((x) => x.id === c.id);
    if (i >= 0) all[i] = c;
    else all.push(c);
    this.write('salima.live', all);
  }
  async deleteLive(id: string) {
    this.write('salima.live', (await this.listLive()).filter((x) => x.id !== id));
  }

  async listSubmissions() {
    return this.read<Submission[]>('salima.homework', () => seed().subs);
  }
  async saveSubmission(s: Submission) {
    const all = await this.listSubmissions();
    const i = all.findIndex((x) => x.id === s.id);
    if (i >= 0) all[i] = s;
    else all.push(s);
    this.write('salima.homework', all);
  }
  async deleteSubmission(id: string) {
    this.write('salima.homework', (await this.listSubmissions()).filter((x) => x.id !== id));
  }

  async resetDemo() {
    localStorage.removeItem('salima.homework');
    localStorage.removeItem('salima.students');
    localStorage.removeItem('salima.live');
  }
}

export const backend: Backend = new LocalBackend();
