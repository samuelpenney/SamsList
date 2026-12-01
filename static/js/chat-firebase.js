import { initializeApp } from "https://www.gstatic.com/firebasejs/13.4.0/firebase-app.js";
import { getAuth, signInWithCustomToken } from "https://www.gstatic.com/firebasejs/13.4.0/firebase-auth.js";
import { getFirestore } from "https://www.gstatic.com/firebasejs/13.4.0/firebase-firestore.js";

// Re-export Firestore functions so pages only import from this file
export * from "https://www.gstatic.com/firebasejs/13.4.0/firebase-firestore.js";

const firebaseConfig = {
    apiKey: JSON.parse(document.getElementById("firebase-api-key").textContent),
    authDomain: "sams-b5525.firebaseapp.com",
    projectId: "sams-b5525",
    storageBucket: "sams-b5525.firebasestorage.app",
    messagingSenderId: "504748570274",
    appId: "1:504748570274:web:def157cba9b9087c7209fb"
};

const app = initializeApp(firebaseConfig);
export const db = getFirestore(app);
const auth = getAuth(app);

// Sign the browser into Firebase as the logged-in Django user; returns their id
export async function signIn(token) {
    const cred = await signInWithCustomToken(auth, token);
    return cred.user.uid;
}