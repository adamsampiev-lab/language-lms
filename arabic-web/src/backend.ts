// Thin backend layer. Hosting is not decided yet, so the app only talks to this interface.
// Today everything is stored on the device (localStorage). To use Firebase, Supabase or a Russian-hosted
// server later, write another class with the same methods and swap it at the bottom of this file.

import type { Submission } from './homework';

export type Plan = 'one' | 'group' | 'self';

export interface Student {
  id: string;
  name: string;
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
  lesson: string; // "level/unit/class", e.g. a1/1/1 ("" = not chosen)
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
    { id: 's1', name: 'Anna', plan: 'one', access: true, paid: true },
    { id: 's2', name: 'Daniel', plan: 'group', access: true, paid: false },
    { id: 's3', name: 'Madina', plan: 'self', access: true, paid: true },
    { id: 's4', name: 'Zarina', plan: 'group', access: true, paid: true },
    { id: 's5', name: 'Ruslan', plan: 'self', access: false, paid: false },
  ];
  const live: LiveClass[] = [
    { id: 'l1', date: plusDays(1), time: '17:00', kind: 'one', who: 'Anna', lesson: 'a1/0/1', lessonTitle: 'A1 · 0.1 The Arabic alphabet', link: 'https://meet.google.com/demo-class-link', code: 'AR4M7A' },
    { id: 'l2', date: plusDays(2), time: '10:00', kind: 'group', who: 'Group (Daniel, Zarina)', lesson: 'a1/1/1', lessonTitle: 'A1 · 1.1 Welcome', link: 'https://zoom.us/j/0000000000', code: 'ZR8P3K' },
  ];
  const ago = (h: number) => new Date(Date.now() - h * 3600000).toISOString();
  const subs: Submission[] = [
    {
      id: 'h1', studentId: 's1', studentName: 'Anna', classId: 'a1-u00-c01', classTitle: 'The Arabic alphabet',
      task: 'Write the 28 letters in order, three times, saying each name aloud.',
      text: 'ا ب ت ث ج ح خ د ذ ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن ه و ي', photos: [], sentAt: ago(3), status: 'sent',
    },
    {
      id: 'h2', studentId: 's4', studentName: 'Zarina', classId: 'a1-u01-c01', classTitle: 'Welcome',
      task: 'Say hello and give your name in Arabic.',
      text: 'مَرْحَبًا! اِسْمِي زَرِينَة.', photos: [], sentAt: ago(30),
      status: 'reviewed', stars: 5, comment: 'Very good, Zarina! Clear and correct. Next time add where you are from.', reviewedAt: ago(20),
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
    return new Set<string>(this.read<string[]>('arabic.done', () => []));
  }
  async markDone(classId: string, done: boolean) {
    const set = await this.getDone();
    if (done) set.add(classId);
    else set.delete(classId);
    this.write('arabic.done', [...set]);
  }

  async listStudents() {
    return this.read<Student[]>('arabic.students', () => seed().students);
  }
  async saveStudent(s: Student) {
    const all = await this.listStudents();
    const i = all.findIndex((x) => x.id === s.id);
    if (i >= 0) all[i] = s;
    else all.push(s);
    this.write('arabic.students', all);
  }
  async deleteStudent(id: string) {
    this.write('arabic.students', (await this.listStudents()).filter((x) => x.id !== id));
  }

  async listLive() {
    return this.read<LiveClass[]>('arabic.live', () => seed().live);
  }
  async saveLive(c: LiveClass) {
    const all = await this.listLive();
    const i = all.findIndex((x) => x.id === c.id);
    if (i >= 0) all[i] = c;
    else all.push(c);
    this.write('arabic.live', all);
  }
  async deleteLive(id: string) {
    this.write('arabic.live', (await this.listLive()).filter((x) => x.id !== id));
  }

  async listSubmissions() {
    return this.read<Submission[]>('arabic.homework', () => seed().subs);
  }
  async saveSubmission(s: Submission) {
    const all = await this.listSubmissions();
    const i = all.findIndex((x) => x.id === s.id);
    if (i >= 0) all[i] = s;
    else all.push(s);
    this.write('arabic.homework', all);
  }
  async deleteSubmission(id: string) {
    this.write('arabic.homework', (await this.listSubmissions()).filter((x) => x.id !== id));
  }

  async resetDemo() {
    localStorage.removeItem('arabic.homework');
    localStorage.removeItem('arabic.students');
    localStorage.removeItem('arabic.live');
  }
}

export const backend: Backend = new LocalBackend();
