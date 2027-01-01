// Firebase web config of Sharh's OWN project (Firebase console > Project settings > Your apps).
// Empty on purpose until that project exists: the app then runs as a demo, with accounts and
// lessons kept in this browser only. Never paste the config of another app here.
export const FIREBASE = {
  apiKey: '',
  authDomain: '',
  projectId: '',
  storageBucket: '',
  messagingSenderId: '',
  appId: '',
};
// The demo build (VITE_DEMO=1) runs without the server even when the config is filled in.
export const USES_FIREBASE = !import.meta.env.VITE_DEMO && !!FIREBASE.apiKey;
