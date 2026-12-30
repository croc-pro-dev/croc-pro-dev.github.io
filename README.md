# Croc

Bilingual static site in English and Polish. Plain HTML and one shared stylesheet. No build step.

The site has three thematic hubs: Project Zomboid, Oxygen Not Included, and OBS TTS. Each hub holds the guides, tools, and notes for that game or topic. There is no separate global wiki index.

## Pages

- `index.html` — English home
- `project-zomboid.html` — Project Zomboid hub
- `oxygen-not-included.html` — Oxygen Not Included hub
- `obs-tts.html` — OBS TTS hub
- `wiki/project-zomboid-animals.html` — vanilla animals, breeding and weight (English)
- `wiki/project-zomboid-crops.html` — vanilla crops reference and planner (English)
- `wiki/oni-rocket-planner.html` — Croc's Rocket Planner for Oxygen Not Included Spaced Out (English)
- `pl/index.html` — Polish home
- `pl/project-zomboid.html` — Polish Project Zomboid hub
- `pl/oxygen-not-included.html` — Polish Oxygen Not Included hub
- `pl/obs-tts.html` — Polish OBS TTS hub

Styles: `assets/styles.css`. The channel emblem is `assets/croc-logo.png`. It is 70×70 pixels. The header shows it at 36×36 and each homepage hero shows it at 70×70. Do not display it larger than 70 CSS pixels. The three interactive pages use only `assets/wiki-nav.css` for the added site bar, so their own styles stay intact. Workshop icons are stored in `assets/mods/`. The OBS TTS pages preview `downloads/squiso-script.txt`.

## YouTube and Twitch

- YouTube: `https://www.youtube.com/@crocproplayer`
- Twitch: `https://www.twitch.tv/crocproplayer`

On every standard page, YouTube and Twitch sit in the header navigation row and again in the footer. Both homepages also put them in the hero as buttons. The three interactive pages link them in the bar at the top and at the bottom.

## External links

Every external anchor whose `href` starts with `https://` or `http://` uses `target="_blank"` and `rel="noopener noreferrer"`. Internal relative links stay in the same tab.

## Steam Workshop mods

Every Steam Workshop mod entry, in both languages, must include a concise two-sentence description of what the mod does (from its Steam Workshop page) and its Steam icon stored locally as `assets/mods/<mod-id>.<ext>`, never hotlinked.

## Adding an article

Write the article in HTML. Put English pages in `wiki/` and Polish pages in `pl/wiki/`. Give the article `class="wiki-content"` so headings, lists, code, quotes, images, and tables pick up the shared styles. Wrap a wide table in `<div class="table-scroll">`. Store images for these articles in `assets/wiki-images/` and link them with a relative path.

Add the new article link only on the matching game or topic hub, in that hub's section. For a Project Zomboid article, add it under `project-zomboid.html#wiki-tools` and `pl/project-zomboid.html#wiki-tools`. For Oxygen Not Included, use `#wiki-tools` on both ONI hubs. For a streaming tool, use `obs-tts.html#tools` and `pl/obs-tts.html#tools`. Then update the count line on the matching card on both homepages. If the Polish page is not translated yet, point the Polish hub link at the English page and mark it `(EN)`.

Minimal English article, saved as `wiki/notes.html`:

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Notes — CrocProPlayer</title>
  <link rel="icon" type="image/png" href="../assets/croc-logo.png">
  <link rel="alternate" hreflang="en" href="notes.html">
  <link rel="alternate" hreflang="pl" href="../pl/wiki/notes.html">
  <link rel="stylesheet" href="../assets/styles.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="container bar">
      <a class="brand" href="../index.html">
        <img src="../assets/croc-logo.png" width="36" height="36" alt="">
        CrocProPlayer
      </a>
      <nav class="primary" aria-label="Navigation">
        <ul>
          <li><a href="../index.html">Home</a></li>
          <li><a href="../project-zomboid.html">Project Zomboid</a></li>
          <li><a href="../oxygen-not-included.html">Oxygen Not Included</a></li>
          <li><a href="../obs-tts.html">OBS TTS</a></li>
          <li class="ext"><a href="https://www.youtube.com/@crocproplayer" target="_blank" rel="noopener noreferrer">YouTube</a></li>
          <li><a href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">Twitch</a></li>
        </ul>
      </nav>
      <nav class="lang" aria-label="Language">
        <span aria-current="true" lang="en">EN</span>
        <a href="../pl/wiki/notes.html" hreflang="pl" lang="pl">PL</a>
      </nav>
    </div>
  </header>
  <main id="main">
    <div class="container">
      <p><a href="../project-zomboid.html">← Project Zomboid</a></p>
      <article class="wiki-content">
        <h1>Notes</h1>
        <p>Article text.</p>
      </article>
    </div>
  </main>
  <footer class="site-footer">
    <div class="container">
      <p>CrocProPlayer</p>
      <nav class="channels" aria-label="Channels">
        <a href="https://www.youtube.com/@crocproplayer" target="_blank" rel="noopener noreferrer">YouTube</a>
        <a href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">Twitch</a>
      </nav>
    </div>
  </footer>
</body>
</html>
```

Polish page, saved as `pl/wiki/notes.html`. Paths climb two levels (`../../`) to the site root for the stylesheet, favicon, logo, English article, and English home. Hub links stay inside `pl/` (`../`).

```html
<!DOCTYPE html>
<html lang="pl">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Notatki — CrocProPlayer</title>
  <link rel="icon" type="image/png" href="../../assets/croc-logo.png">
  <link rel="alternate" hreflang="en" href="../../wiki/notes.html">
  <link rel="alternate" hreflang="pl" href="notes.html">
  <link rel="stylesheet" href="../../assets/styles.css">
</head>
<body>
  <a class="skip" href="#main">Przejdź do treści</a>
  <header class="site-header">
    <div class="container bar">
      <a class="brand" href="../index.html">
        <img src="../../assets/croc-logo.png" width="36" height="36" alt="">
        CrocProPlayer
      </a>
      <nav class="primary" aria-label="Nawigacja">
        <ul>
          <li><a href="../index.html">Strona główna</a></li>
          <li><a href="../project-zomboid.html">Project Zomboid</a></li>
          <li><a href="../oxygen-not-included.html">Oxygen Not Included</a></li>
          <li><a href="../obs-tts.html">OBS TTS</a></li>
          <li class="ext"><a href="https://www.youtube.com/@crocproplayer" target="_blank" rel="noopener noreferrer">YouTube</a></li>
          <li><a href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">Twitch</a></li>
        </ul>
      </nav>
      <nav class="lang" aria-label="Język">
        <a href="../../wiki/notes.html" hreflang="en" lang="en">EN</a>
        <span aria-current="true" lang="pl">PL</span>
      </nav>
    </div>
  </header>
  <main id="main">
    <div class="container">
      <p><a href="../project-zomboid.html">← Project Zomboid</a></p>
      <article class="wiki-content">
        <h1>Notatki</h1>
        <p>Treść artykułu.</p>
      </article>
    </div>
  </main>
  <footer class="site-footer">
    <div class="container">
      <p>CrocProPlayer</p>
      <nav class="channels" aria-label="Kanały">
        <a href="https://www.youtube.com/@crocproplayer" target="_blank" rel="noopener noreferrer">YouTube</a>
        <a href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">Twitch</a>
      </nav>
    </div>
  </footer>
</body>
</html>
```

## GitHub Pages

Publish from the repository root. The site is static and needs no build. Relative links keep the pages working on a project subpath.
