# Adhyapak Setu
Faculty and teaching jobs tracker, created by Dr. Jigneshkumar P. Desai.
## Turn on sign-in
1. At console.firebase.google.com create a project, then add a Web app.
2. Authentication > Sign-in method: enable Email/Password and Google.
3. Authentication > Settings > Authorized domains: add djignesh02.github.io
4. Firestore Database: create it in production mode, then paste firestore.rules under Rules and publish.
5. Edit config.js: replace null with the firebaseConfig object shown for your Web app.

The web config is meant to be public. The rules are what keep each person's records private, so publish them.
