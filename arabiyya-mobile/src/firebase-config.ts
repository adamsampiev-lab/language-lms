// Firebase web config of the project yusr-arabic (Firebase console > Project settings > Your apps,
// or `npx firebase-tools apps:sdkconfig WEB --project yusr-arabic`). These values are not secret:
// every Firebase website ships them. Leave apiKey empty to run in DEMO mode: accounts and live
// lessons are then kept in this browser only (two tabs of the same browser can try the live sync).
export const FIREBASE = {
  apiKey: '',
  authDomain: 'yusr-arabic.firebaseapp.com',
  projectId: 'yusr-arabic',
  storageBucket: 'yusr-arabic.firebasestorage.app',
  messagingSenderId: '',
  appId: '',
};
export const USES_FIREBASE = !!FIREBASE.apiKey;
