// Firebase web config of the project yusr-arabic (Firebase console > Project settings > Your apps,
// or `npx firebase-tools apps:sdkconfig WEB --project yusr-arabic`). These values are not secret:
// every Firebase website ships them. Leave apiKey empty to run in DEMO mode: accounts and live
// lessons are then kept in this browser only (two tabs of the same browser can try the live sync).
export const FIREBASE = {
  apiKey: 'AIzaSyDP7HdBn-tLztqiFsSklo3CV61A4mpR0uU',
  authDomain: 'yusr-arabic.firebaseapp.com',
  projectId: 'yusr-arabic',
  storageBucket: 'yusr-arabic.firebasestorage.app',
  messagingSenderId: '1033609808075',
  appId: '1:1033609808075:web:00a030021bb63ec35ab34e',
};
// The demo build (VITE_DEMO=1, used for the Claude artifact) runs without the server.
export const USES_FIREBASE = !!FIREBASE.apiKey && !import.meta.env.VITE_DEMO;
