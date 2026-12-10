MENU 3D / AR  -  how to put it online and connect your QR code
================================================================

WHAT YOU HAVE
  index.html            the menu page (customer taps "Voir en 3D")
  models/rice_plate.glb the 3D dish
  js/model-viewer.min.js the 3D viewer (included, no internet library needed)
  make_qr.py            makes the QR code image for your link

STEP 1 - PUT THE FOLDER ONLINE (free, 2 minutes, must be HTTPS for AR)
  Easiest: go to  https://app.netlify.com/drop  and drag this whole folder onto the page.
  You get a link like  https://something.netlify.app
  (GitHub Pages or Cloudflare Pages also work.)

STEP 2 - MAKE THE QR CODE
  pip install segno
  python make_qr.py https://something.netlify.app          -> qr_menu.png (whole menu)
  python make_qr.py https://something.netlify.app/#riz riz -> qr_riz.png  (opens that dish straight in 3D)
  Print the PNG, or use the SVG for large prints. (Any online QR generator also works with the same link.)

WHAT THE CUSTOMER SEES
  Scan -> menu -> "Voir en 3D":
    - phone that supports AR: the back camera opens straight away and the dish appears at real size on the table
      (iPhone Safari, or Android Chrome with Google Play Services for AR; the model is pre-loaded in the background)
    - laptop / phone without AR / AR fails or the model is not loaded yet: the normal 3D viewer opens
      (turn and zoom with a finger; on AR phones it also has a "Voir sur ma table (AR)" button)
  A direct dish link (https://your-site/#riz) always opens the 3D viewer first, because browsers only allow
  the camera to start after a tap.

ADD MORE DISHES
  1. Put the new .glb into the models/ folder.
  2. In index.html, add a line inside DISHES:
     { id: "tajine", name: "Tajine", desc: "...", price: "900 DA", model: "models/tajine.glb" },
  3. Upload the folder again. Direct link to it:  https://your-site/#tajine
