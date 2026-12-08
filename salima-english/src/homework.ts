// Homework: what a student sends and what the tutor sends back.
export interface Submission {
  id: string;
  studentId: string;
  studentName: string;
  classId: string; // e.g. kids-a1-u01-c04
  classTitle: string;
  task: string; // homework text at the time of sending
  text: string;
  photos: string[]; // data URLs (small JPEGs)
  audio?: string; // data URL of a voice recording
  sentAt: string; // ISO
  status: 'sent' | 'reviewed' | 'redo';
  stars?: number; // 1-5
  comment?: string;
  reviewedAt?: string;
}

/** kids-a1-u01-c04 -> /kids/a1/1/4 (hash route to open the lesson) */
export function classPath(classId: string): string | null {
  const m = classId.match(/^(.+)-([^-]+)-u(\d+)-c(\d+)$/);
  return m ? `/${m[1]}/${m[2]}/${Number(m[3])}/${Number(m[4])}` : null;
}

/** Shrinks a phone photo to a small JPEG so it fits in the demo's device storage. */
export function photoToDataUrl(file: File, max = 1000, quality = 0.72): Promise<string> {
  return new Promise((resolve, reject) => {
    const img = new Image();
    const url = URL.createObjectURL(file);
    img.onload = () => {
      const k = Math.min(1, max / Math.max(img.width, img.height));
      const c = document.createElement('canvas');
      c.width = Math.round(img.width * k);
      c.height = Math.round(img.height * k);
      c.getContext('2d')!.drawImage(img, 0, 0, c.width, c.height);
      URL.revokeObjectURL(url);
      resolve(c.toDataURL('image/jpeg', quality));
    };
    img.onerror = () => {
      URL.revokeObjectURL(url);
      reject(new Error('image'));
    };
    img.src = url;
  });
}

export function blobToDataUrl(b: Blob): Promise<string> {
  return new Promise((resolve, reject) => {
    const r = new FileReader();
    r.onload = () => resolve(String(r.result));
    r.onerror = () => reject(new Error('read'));
    r.readAsDataURL(b);
  });
}
