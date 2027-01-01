#!/usr/bin/env python3
import html
import re
import unicodedata
from pathlib import Path

import markdown
from bs4 import BeautifulSoup, NavigableString

ROOT = Path(__file__).resolve().parents[1]
SRC = Path("/workspace/croc-site-src/mod-wikis")
OUT = ROOT / "wiki" / "mods"
EM = "\u2014"
URL_RE = re.compile(r"https?://[^\s<>\"')\]]+")

PAGES = [
    {
        "slug": "diy-deep-cycle-batteries",
        "source": SRC / "diy-deep-cycle-batteries.en.md",
        "title": "DIY Deep Cycle Batteries: Recipes",
        "description": "Recipes for Croc's DIY Deep Cycle Batteries: new batteries, repairs and electrical wire.",
        "intro": "Recipes for Croc's DIY Deep Cycle Batteries: new batteries, repairs and electrical wire.",
        "steam": [("Croc's DIY Deep Cycle Batteries recipes", "3837952144")],
        "collapsible": False,
        "strip_first_paragraph": False,
    },
    {
        "slug": "animal-tracking-overhaul",
        "source": SRC / "animal-tracking-overhaul.en.md",
        "title": "Animal Tracking Overhaul",
        "description": "Search the woods and fields for Wild Dung and follow the scent to a nearby animal.",
        "intro": "Search the woods and fields for Wild Dung. Picking it up while foraging places one animal nearby and your character says which way it is. The animal is a normal animal from the base game, out past the usual herds and dens.",
        "steam": [("Animal Tracking Overhaul", "3800487942")],
        "collapsible": False,
        "strip_first_paragraph": True,
    },
    {
        "slug": "companion-dogs",
        "source": SRC / "companion-dogs.en.md",
        "title": "Companion Dogs",
        "description": "Taming, care, orders, breeds and vet care for Companion Dogs and its breed packs.",
        "intro": "Taming, care, orders, breeds and vet care for your dogs.",
        "steam": [
            ("Companion Dogs [BETA]", "3740052292"),
            ("CD: Rottweiler", "3762296152"),
            ("CD: Doberman", "3770795385"),
            ("CD: Labrador", "3779327129"),
            ("CD: Belgian Malinois", "3808688990"),
            ("CD: Pug", "3787202559"),
        ],
        "collapsible": False,
        "strip_first_paragraph": False,
    },
    {
        "slug": "rv-interior-rules",
        "source": SRC / "rv-interior-rules.en.md",
        "title": "RV Interior Rules: Adding a Room to a Car or Truck",
        "description": "How RV interiors attach to cars and trucks, and what admins can change.",
        "intro": "How RV interiors attach to cars and trucks, and what admins can change.",
        "steam": [
            ("[B42]Project RV Interior", "3543229299"),
            ("RV Interior Expansion [B42]", "3618427553"),
            ("RV Interior Expansion Part 2 [B42]", "3622163276"),
            ("RV Interior Manager", "3704055215"),
        ],
        "collapsible": False,
        "strip_first_paragraph": False,
    },
    {
        "slug": "vanilla-foods-expanded",
        "source": SRC / "vanilla-foods-expanded.en.md",
        "title": "Vanilla Foods Expanded",
        "description": "Every recipe Vanilla Foods Expanded adds, from sourdough and cheese to beer and wine.",
        "intro": "Every recipe the mod adds, from sourdough and cheese to beer and wine.",
        "steam": [("Vanilla Foods Expanded", "3577903007")],
        "collapsible": True,
        "strip_first_paragraph": False,
    },
    {
        "slug": "wounds-overhaul",
        "source": SRC / "wounds-overhaul.en.md",
        "title": "Wounds Overhaul",
        "description": "Sepsis, bleeding, fractures, stitches and burns, and how to treat them.",
        "intro": "Sepsis, bleeding, fractures, stitches and burns, and how to treat them.",
        "steam": [("Wounds Overhaul [B42]", "3775026731")],
        "collapsible": False,
        "strip_first_paragraph": False,
    },
]


def replace_em_dashes(text):
    heading_n = 0
    other_n = 0
    out = []
    in_fence = False
    for line in text.splitlines(keepends=True):
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        is_heading = (not in_fence) and stripped.startswith("#")
        count = line.count(EM)
        if is_heading:
            heading_n += count
            line = re.sub(r"[ \t]*" + EM + r"[ \t]*", ": ", line)
        else:
            other_n += count
            line = re.sub(r"[ \t]*" + EM + r"[ \t]*", ", ", line)
        out.append(line)
    return "".join(out), heading_n, other_n


def slugify(value):
    value = unicodedata.normalize("NFKD", value)
    value = value.encode("ascii", "ignore").decode("ascii")
    value = re.sub(r"[^\w\s-]", "", value).strip().lower()
    value = re.sub(r"[-\s]+", "-", value)
    return value.strip("-")


def unique_id(base, used):
    base = base or "section"
    if base not in used:
        used.add(base)
        return base
    n = 2
    while f"{base}-{n}" in used:
        n += 1
    made = f"{base}-{n}"
    used.add(made)
    return made


def linkify_urls(scope):
    for node in list(scope.find_all(string=True)):
        parent = node.parent
        if parent is None or parent.name in {"a", "code", "pre", "script", "style"}:
            continue
        text = str(node)
        if "http://" not in text and "https://" not in text:
            continue
        matches = list(URL_RE.finditer(text))
        if not matches:
            continue
        last = 0
        for match in matches:
            if match.start() > last:
                node.insert_before(scope.new_string(text[last:match.start()]))
            anchor = scope.new_tag("a", href=match.group(0))
            anchor.string = match.group(0)
            node.insert_before(anchor)
            last = match.end()
        if last < len(text):
            node.insert_before(scope.new_string(text[last:]))
        node.extract()


def mark_external_links(scope):
    for anchor in scope.find_all("a", href=True):
        href = anchor["href"]
        if href.startswith("http://") or href.startswith("https://"):
            anchor["target"] = "_blank"
            anchor["rel"] = "noopener noreferrer"


def wrap_tables(scope):
    for table in scope.find_all("table"):
        parent = table.parent
        if parent and parent.name == "div" and "table-scroll" in parent.get("class", []):
            continue
        wrapper = scope.new_tag("div", attrs={"class": "table-scroll"})
        table.wrap(wrapper)


def ensure_heading_ids(sections):
    used = set()
    for sec in sections:
        heading = sec["heading"]
        current = heading.get("id") or ""
        if current and current not in used:
            used.add(current)
            continue
        base = slugify(heading.get_text(" ", strip=True))
        if current and current in used:
            base = slugify(current) or base
        heading["id"] = unique_id(base, used)


def build_body(html_fragment, collapsible, intro, strip_first_paragraph):
    soup = BeautifulSoup('<div id="md-root">' + html_fragment + "</div>", "html.parser")
    root = soup.select_one("#md-root")
    linkify_urls(root)
    mark_external_links(root)
    wrap_tables(root)
    if strip_first_paragraph:
        expected = " ".join(intro.split())
        for child in list(root.children):
            if getattr(child, "name", None) != "p":
                continue
            found = " ".join(child.get_text().split())
            if found != expected:
                raise SystemExit(
                    "intro paragraph does not match the first body paragraph:\n"
                    + found
                )
            child.extract()
            break
        else:
            raise SystemExit("no paragraph to move into the intro")
    nodes = []
    for child in list(root.contents):
        if isinstance(child, NavigableString) and not str(child).strip():
            continue
        nodes.append(child.extract())
    preamble = []
    sections = []
    current = None
    for node in nodes:
        name = getattr(node, "name", None)
        if name in {"h2", "h3"}:
            current = {"heading": node, "level": name, "rest": []}
            sections.append(current)
        elif current is None:
            preamble.append(node)
        else:
            current["rest"].append(node)
    ensure_heading_ids(sections)
    toc = []
    for sec in sections:
        heading = sec["heading"]
        toc.append((sec["level"], heading["id"], heading.get_text(" ", strip=True)))
    container = soup.new_tag("div", id="wiki-body")
    for node in preamble:
        container.append(node)
    for sec in sections:
        heading = sec["heading"]
        if collapsible and sec["level"] == "h3":
            details = soup.new_tag("details")
            details["class"] = ["recipe", "wiki-section"]
            details["id"] = heading["id"]
            del heading["id"]
            summary = soup.new_tag("summary")
            summary.append(heading)
            details.append(summary)
            for node in sec["rest"]:
                details.append(node)
            container.append(details)
        else:
            section = soup.new_tag("section")
            section["class"] = "wiki-section"
            section.append(heading)
            for node in sec["rest"]:
                section.append(node)
            container.append(section)
    return str(container), toc, soup


def render_toc(toc):
    parts = [
        '<nav class="wiki-toc" aria-label="Contents">',
        '<p class="wiki-toc-title">Contents</p>',
        "<ul>",
    ]
    open_h2 = False
    open_sub = False
    for level, hid, text in toc:
        link = f'<a href="#{html.escape(hid, quote=True)}">{html.escape(text)}</a>'
        if level == "h2":
            if open_sub:
                parts.append("</ul>")
                open_sub = False
            if open_h2:
                parts.append("</li>")
            parts.append(f"<li>{link}")
            open_h2 = True
        else:
            if not open_h2:
                parts.append(f"<li>{link}</li>")
                continue
            if not open_sub:
                parts.append("<ul>")
                open_sub = True
            parts.append(f"<li>{link}</li>")
    if open_sub:
        parts.append("</ul>")
    if open_h2:
        parts.append("</li>")
    parts.append("</ul>")
    parts.append("</nav>")
    return "\n".join(parts)


def steam_line(links):
    anchors = []
    for label, workshop_id in links:
        href = "https://steamcommunity.com/sharedfiles/filedetails/?id=" + workshop_id
        anchors.append(
            f'<a href="{html.escape(href, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(label)}</a>'
        )
    return '<p class="wiki-steam">Steam Workshop: ' + ", ".join(anchors) + "</p>"


def intro_html(intro):
    chunks = [part.strip() for part in intro.split("\n\n") if part.strip()]
    return "\n".join(
        f'<p class="wiki-intro">{html.escape(part)}</p>' for part in chunks
    )


def actions_html(collapsible):
    if not collapsible:
        return ""
    return """<div class="wiki-actions">
        <button type="button" id="wiki-expand">Expand all</button>
        <button type="button" id="wiki-collapse">Collapse all</button>
      </div>
      """


PAGE_JS = """<script>
(function () {
  var input = document.getElementById("wiki-search");
  var count = document.getElementById("wiki-search-count");
  var sections = Array.prototype.slice.call(document.querySelectorAll(".wiki-section"));
  var savedOpen = null;
  function apply() {
    var q = input.value.trim().toLowerCase();
    if (!q) {
      sections.forEach(function (section) {
        section.hidden = false;
        if (section.tagName === "DETAILS" && savedOpen) section.open = savedOpen[section.id] === true;
      });
      savedOpen = null;
      count.textContent = "";
      return;
    }
    if (!savedOpen) {
      savedOpen = {};
      sections.forEach(function (section) {
        if (section.tagName === "DETAILS") savedOpen[section.id] = section.open;
      });
    }
    var n = 0;
    sections.forEach(function (section) {
      var match = section.textContent.toLowerCase().indexOf(q) !== -1;
      section.hidden = !match;
      if (match) {
        n += 1;
        if (section.tagName === "DETAILS") section.open = true;
      }
    });
    count.textContent = n === 0 ? "No matches" : (n + " section" + (n === 1 ? "" : "s"));
  }
  input.addEventListener("input", apply);
  var expand = document.getElementById("wiki-expand");
  var collapse = document.getElementById("wiki-collapse");
  function eachRecipe(open) {
    document.querySelectorAll("details.recipe").forEach(function (item) { item.open = open; });
  }
  if (expand) expand.addEventListener("click", function () { eachRecipe(true); });
  if (collapse) collapse.addEventListener("click", function () { eachRecipe(false); });
  function openTarget(el) {
    if (!el) return;
    var details = el.tagName === "DETAILS" ? el : (el.closest ? el.closest("details") : null);
    if (details) details.open = true;
  }
  document.querySelectorAll(".wiki-toc a").forEach(function (anchor) {
    anchor.addEventListener("click", function () {
      var id = decodeURIComponent(anchor.getAttribute("href").slice(1));
      openTarget(document.getElementById(id));
    });
  });
  function openHash() {
    if (!location.hash || location.hash.length < 2) return;
    openTarget(document.getElementById(decodeURIComponent(location.hash.slice(1))));
  }
  openHash();
  window.addEventListener("hashchange", openHash);
})();
</script>
"""


def render_page(page, body_html, toc):
    title = page["title"]
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} | CrocProPlayer</title>
  <meta name="description" content="{html.escape(page["description"], quote=True)}">
  <link rel="icon" type="image/png" href="../../assets/croc-logo.png">
  <link rel="stylesheet" href="../../assets/styles.css">
  <link rel="stylesheet" href="mod-wiki.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="container bar">
      <a class="brand" href="../../index.html">
        <img src="../../assets/croc-logo.png" width="36" height="36" alt="">
        CrocProPlayer
      </a>
      <nav class="primary" aria-label="Navigation">
        <ul>
          <li><a href="../../index.html">Home</a></li>
          <li><a href="../../project-zomboid.html" aria-current="page">Project Zomboid</a></li>
          <li><a href="../../oxygen-not-included.html">Oxygen Not Included</a></li>
          <li><a href="../../obs-tts.html">OBS TTS</a></li>
          <li class="ext"><a href="https://www.youtube.com/@crocproplayer" target="_blank" rel="noopener noreferrer">YouTube</a></li>
          <li><a href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">Twitch</a></li>
        </ul>
      </nav>
      <nav class="lang" aria-label="Language">
        <span aria-current="true" lang="en">EN</span>
        <a href="../../pl/project-zomboid.html" hreflang="pl" lang="pl">PL</a>
      </nav>
    </div>
  </header>
  <main id="main">
    <div class="container">
      <p><a href="../../project-zomboid.html">← Project Zomboid</a></p>
      <div class="wiki-layout">
        {render_toc(toc)}
        <article class="wiki-content">
          <h1>{html.escape(title)}</h1>
          {intro_html(page["intro"])}
          {steam_line(page["steam"])}
          {actions_html(page["collapsible"])}
          <div class="wiki-search">
            <label for="wiki-search">Search this page</label>
            <input type="search" id="wiki-search">
            <span id="wiki-search-count" aria-live="polite"></span>
          </div>
          {body_html}
        </article>
      </div>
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
  {PAGE_JS}
</body>
</html>
"""


def convert_markdown(text):
    return markdown.markdown(
        text,
        extensions=["tables", "sane_lists", "fenced_code", "toc"],
    )


def meaningful_lines(text):
    lines = []
    in_fence = False
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            if stripped:
                lines.append(stripped)
            continue
        if not stripped or stripped == "---":
            continue
        if re.fullmatch(r"\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)+\|?", stripped):
            continue
        if stripped.startswith("#"):
            stripped = stripped.lstrip("#").strip()
        if stripped.startswith("|"):
            cells = [cell.strip() for cell in stripped.strip("|").split("|")]
            for cell in cells:
                cell = cell.strip("`").strip()
                if cell:
                    lines.append(cell)
            continue
        stripped = re.sub(r"^[-*]\s+", "", stripped)
        stripped = re.sub(r"^\d+\.\s+", "", stripped)
        stripped = stripped.replace("**", "").replace("`", "").replace("*", "")
        if stripped:
            lines.append(stripped)
    return lines


def squash_text(value):
    value = " ".join(value.split())
    value = re.sub(r"\s+([.,;:)\]])", r"\1", value)
    value = re.sub(r"([(\[])\s+", r"\1", value)
    return value


def assert_faithful(slug, source_text, page_html):
    soup = BeautifulSoup(page_html, "html.parser")
    page_text = squash_text(soup.get_text(" ", strip=True))
    missing = []
    for line in meaningful_lines(source_text):
        needle = squash_text(line.replace("**", "").replace("`", "").replace("*", ""))
        if len(needle) < 8:
            continue
        if needle not in page_text:
            missing.append(needle)
    if missing:
        preview = "\n".join(missing[:12])
        raise SystemExit(f"{slug}: {len(missing)} source lines missing from the page:\n{preview}")


def build_one(page):
    source = Path(page["source"])
    raw = source.read_text(encoding="utf-8")
    replaced, heading_n, other_n = replace_em_dashes(raw)
    fragment = convert_markdown(replaced)
    body_html, toc, _soup = build_body(
        fragment,
        page["collapsible"],
        page["intro"],
        page["strip_first_paragraph"],
    )
    page_html = render_page(page, body_html, toc)
    assert_faithful(page["slug"], replaced, page_html)
    if page["strip_first_paragraph"]:
        assert_faithful(page["slug"], page["intro"], page_html)
    return page_html, heading_n, other_n


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    total_h = 0
    total_o = 0
    for page in PAGES:
        source = Path(page["source"])
        if not source.is_file():
            print(f"skip {page['slug']}: source does not exist: {source}")
            continue
        page_html, heading_n, other_n = build_one(page)
        dest = OUT / f"{page['slug']}.html"
        dest.write_text(page_html, encoding="utf-8")
        total_h += heading_n
        total_o += other_n
        print(
            f"wrote {dest.relative_to(ROOT)}: "
            f"{heading_n} em dash(es) in headings, {other_n} elsewhere"
        )
    print(f"em dashes replaced: {total_h} in headings, {total_o} elsewhere, {total_h + total_o} total")


if __name__ == "__main__":
    main()
