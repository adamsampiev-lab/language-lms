// Firebase web config of Barq's own project (Firebase console > Project settings > Your apps).
// Not created yet: while apiKey is empty the app runs in DEMO mode, with accounts and live lessons
// kept in this browser only. Never put the config of another tutor's app here.
export const FIREBASE = {
  apiKey: '',
  authDomain: '',
  projectId: '',
  storageBucket: '',
  messagingSenderId: '',
  appId: '',
};
// The demo build (VITE_DEMO=1, used for the Claude artifact) runs without the server.
export const USES_FIREBASE = !!FIREBASE.apiKey && !import.meta.env.VITE_DEMO;
