# Ex.06 Book Front Cover Page Design
## Date:08-12-2026

## AIM:
To design a book front cover page using HTML and CSS.

## DESIGN STEPS:

### Step 1:
Create a Django Admin project.

### Step 2:
Create an app in the Django interface.

### Step 3:
Create a folder named 'static' in the app folder.

### Step 4:
Create a new HTML file in the static folder.

### Step 5:
Write the HTML code with relevant CSS properties.

### Step 6:
Choose the appropriate style and color scheme.

### Step 7:
Insert the images in their appropriate places.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM:
~~~

book.html

<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Starlight Runner — Book Cover</title>
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main class="cover" aria-label="Anime-inspired book cover">
    <div class="sun"></div>

    <div class="hero">
      <div class="body"></div>
      <div class="face"></div>
      <div class="hair"></div>
    </div>

    <header>
      <div class="topline">A story beyond the stars</div>
      <h1 class="title">Starlight<br>Runner</h1>
      <p class="subtitle">The last journey home</p>
    </header>

    <p class="author">Prakash</p>
  </main>
</body>
</html>

style.css

* {
  box-sizing: border-box;
}

body {
  margin: 0;
  min-height: 100vh;
  display: grid;
  place-items: center;
  background: #111426;
  color: white;
  font-family: "Trebuchet MS", Arial, sans-serif;
}

.cover {
  position: relative;
  isolation: isolate;
  overflow: hidden;
  width: min(390px, 92vw);
  aspect-ratio: 2 / 3;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 10% 9%;
  text-align: center;
  background:
    radial-gradient(ellipse at 50% 43%, #ffcf8c 0 5%, #f77a77 16%, transparent 43%),
    linear-gradient(180deg, #15274f 0%, #503c78 43%, #ed766f 72%, #211d40 100%);
  box-shadow: 0 24px 70px #0009;
}

.cover::before {
  content: "";
  position: absolute;
  z-index: -1;
  inset: 0;
  background:
    radial-gradient(circle at 18% 17%, #fff 0 1px, transparent 2px),
    radial-gradient(circle at 80% 12%, #fff 0 1px, transparent 2px),
    radial-gradient(circle at 76% 32%, #ffe6ba 0 1px, transparent 2px),
    radial-gradient(circle at 24% 38%, #fff 0 1px, transparent 2px),
    radial-gradient(circle at 87% 51%, #fff 0 1px, transparent 2px),
    radial-gradient(circle at 12% 56%, #fff 0 1px, transparent 2px),
    linear-gradient(transparent 63%, #101329 64%);
}

.sun {
  position: absolute;
  z-index: -1;
  width: 52%;
  aspect-ratio: 1;
  border-radius: 50%;
  top: 31%;
  left: 24%;
  background: linear-gradient(#ffe6ad, #f2a078);
  box-shadow: 0 0 45px #ffb27d88;
}

.hero {
  position: absolute;
  z-index: -1;
  left: 50%;
  bottom: 15%;
  width: 43%;
  height: 48%;
  transform: translateX(-50%);
}

.hair {
  position: absolute;
  left: 17%;
  top: 2%;
  width: 66%;
  height: 38%;
  background: #171b36;
  border-radius: 48% 52% 38% 42%;
  clip-path: polygon(
    0 35%, 8% 5%, 24% 18%, 34% 0, 48% 18%,
    65% 0, 72% 20%, 100% 9%, 90% 46%, 97% 55%,
    82% 61%, 84% 100%, 18% 100%, 19% 63%, 0 58%
  );
}

.face {
  position: absolute;
  left: 27%;
  top: 14%;
  width: 46%;
  height: 28%;
  background: #f3b18d;
  border-radius: 42% 42% 48% 48%;
}

.face::before {
  content: "";
  position: absolute;
  top: 43%;
  left: 20%;
  width: 12%;
  height: 4px;
  background: #222342;
  box-shadow: 24px 0 #222342;
}

.body {
  position: absolute;
  left: 8%;
  bottom: 0;
  width: 84%;
  height: 62%;
  background: linear-gradient(110deg, #22294c, #53628a 47%, #202541 48%);
  clip-path: polygon(28% 0, 72% 0, 100% 100%, 0 100%);
}

.title {
  margin: 0;
  color: #fff5dc;
  font-size: clamp(2rem, 11vw, 3.4rem);
  line-height: .9;
  letter-spacing: .07em;
  text-transform: uppercase;
  text-shadow: 0 3px 0 #38284c, 0 8px 24px #171329;
}

.subtitle {
  margin: 12px 0 0;
  font-size: .76rem;
  letter-spacing: .28em;
  text-transform: uppercase;
  color: #ffe0c4;
}

.topline {
  font-size: .68rem;
  letter-spacing: .3em;
  text-transform: uppercase;
  color: #ffe5c8;
}

.author {
  margin: 0;
  font-size: 1rem;
  letter-spacing: .24em;
  text-transform: uppercase;
  text-shadow: 0 2px 8px #111;
}
~~~

## OUTPUT:
![alt text](<Screenshot 2026-12-08 230328.png>)

## RESULT:
The program for designing book front cover page using HTML and CSS is completed successfully.
