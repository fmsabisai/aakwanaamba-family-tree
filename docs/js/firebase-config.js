// Public web config for the Aakwanaamba Firebase project (safe to publish; access is controlled by firestore.rules).
export const firebaseConfig = {
  apiKey: "AIzaSyCb_1zjefUZAkErJm44kO-kr3SpeNXk36c",
  authDomain: "aakwanaamba-family-tree.firebaseapp.com",
  projectId: "aakwanaamba-family-tree",
  storageBucket: "aakwanaamba-family-tree.firebasestorage.app",
  messagingSenderId: "733409767072",
  appId: "1:733409767072:web:da0ff8d4311480d046e3c5"
};

// Photo gateway (Google Apps Script web app that keeps photos in a private Drive folder).
// Set after deploying apps-script/Code.gs (Deploy > New deployment > Web app).
export const PHOTO_API = "https://script.google.com/macros/s/AKfycbxBqbjQcPsZ2f1jNC9GcaU-Cl0Z_pG_HnDE_jAJJzvfB7qDlpokiv60e38VNE8voAGO1g/exec";
