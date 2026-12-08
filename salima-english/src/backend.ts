// Thin backend layer. Hosting is not decided yet, so the app only talks to this interface.
// Today it is stored on the device (localStorage). To use Firebase, Supabase or a Russian-hosted
// server later, write another class with the same methods and swap it at the bottom of this file.

export interface Backend {
  /** Class ids the student has marked as done. */
  getDone(): Promise<Set<string>>;
  markDone(classId: string, done: boolean): Promise<void>;
}

class LocalBackend implements Backend {
  private key = 'salima.done';
  async getDone() {
    try {
      return new Set<string>(JSON.parse(localStorage.getItem(this.key) || '[]'));
    } catch {
      return new Set<string>();
    }
  }
  async markDone(classId: string, done: boolean) {
    const set = await this.getDone();
    if (done) set.add(classId);
    else set.delete(classId);
    localStorage.setItem(this.key, JSON.stringify([...set]));
  }
}

export const backend: Backend = new LocalBackend();
