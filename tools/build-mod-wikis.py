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
LIST_RE = re.compile(r"([-*+]|\d+\.)\s+")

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
        "icon": "\U0001f50b",
        "published": ("2026-11-11", "11 Nov 2026"),
        "groups": [
            {"label": "Overview", "sections": ["Skill & Condition", "How to Craft"]},
            {
                "label": "Crafting recipes",
                "sections": [
                    "Make 400Ah Deep Cycle Battery",
                    "Make 200Ah Deep Cycle Battery",
                    "Make Sport Car Battery",
                    "Make Heavy-Duty Car Battery",
                    "Make Standard Car Battery",
                ],
            },
            {
                "label": "Repairs",
                "sections": [
                    "Repair Deep Cycle Battery (Full)",
                    "Light Repair Deep Cycle Battery",
                    "Car Battery Repairs",
                ],
            },
            {
                "label": "Electrical wire",
                "sections": [
                    "Make Electrical Wire from Rubber Gloves",
                    "Put Wire in Roasting Pan",
                    "Take Electrical Wire from Pan",
                ],
            },
        ],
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
        "icon": "\U0001f43e",
        "published": ("2026-12-28", "28 Dec 2026"),
        "groups": [
            {"label": "Overview", "sections": ["The mod", "How a find works"]},
            {"label": "Animals", "sections": ["Animals"]},
            {"label": "Sandbox", "sections": ["Sandbox"]},
            {"label": "Tips", "sections": ["If the line never comes", "A short way to start"]},
        ],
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
        "icon": "\U0001f415",
        "published": ("2026-11-15", "15 Nov 2026"),
        "groups": [
            {"label": "Overview", "sections": ["Mods", "Getting a dog"]},
            {"label": "Care and orders", "sections": ["Daily care", "Orders", "Skills"]},
            {"label": "Breeds and breeding", "sections": ["Breeds", "Wolves", "Breeding", "Gear"]},
            {"label": "Vet care", "sections": ["Vet care"]},
            {"label": "Sandbox and start", "sections": ["Sandbox", "A short way to start"]},
        ],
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
        "icon": "\U0001f690",
        "published": ("2026-10-04", "4 Oct 2026"),
        "groups": [
            {"label": "Overview", "sections": ["What can get an interior"]},
            {"label": "Setup", "sections": ["Load order and server lines", "How a room gets attached"]},
            {"label": "Vehicles", "sections": ["Vehicles with an interior"]},
            {
                "label": "Admin",
                "sections": [
                    "What an admin can do",
                    "Admin checklist for a new car or truck",
                    "Sources",
                ],
            },
        ],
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
        "icon": "\U0001f372",
        "published": ("2026-12-19", "19 Dec 2026"),
        "group_match": "alias",
        "groups": [
            {
                "label": "Overview",
                "sections": [
                    ["How to read", "Jak czytać"],
                    ["Contents", "Spis"],
                    ["Magazines", "Magazyny"],
                ],
            },
            {
                "label": "Cooking",
                "sections": [
                    ["Cooking", "Gotowanie"],
                    ["Meat", "Mięso"],
                    ["Spices", "Przyprawy"],
                    ["Assembled dishes", "Dania składane"],
                ],
            },
            {
                "label": "Baking and dairy",
                "sections": [
                    ["Baking", "Pieczenie"],
                    ["Dairy and cheeses", "Nabiał i sery"],
                    ["Drying", "Suszenie"],
                    ["Toaster", "Toster"],
                ],
            },
            {
                "label": "Drinks and fermentation",
                "sections": [
                    ["Fermentation, beer and wine", "Fermentacja", "Fermentacja, piwo i wino"],
                    ["Drinks", "Napoje"],
                ],
            },
            {
                "label": "Other recipes",
                "sections": [
                    ["Opening, slicing and plating", "Otwieranie, krojenie i nakładanie"],
                    ["Containers and workshop", "Naczynia i warsztat"],
                    ["Game recipes that the mod extends", "Przepisy gry, które mod rozszerza"],
                    ["Dishes you add food to", "Dania, do których dokładasz jedzenie"],
                ],
            },
        ],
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
        "icon": "\U0001fa79",
        "published": ("2026-12-28", "28 Dec 2026"),
        "groups": [
            {
                "label": "Overview",
                "sections": [
                    "What is on from the start",
                    "How to look and treat",
                    "Where it is",
                ],
            },
            {"label": "Bleeding and sepsis", "sections": ["Bleeding", "Sepsis"]},
            {"label": "Injuries", "sections": ["Fractures", "Stitching, glass and a bullet"]},
            {
                "label": "Burns, frostbite and more",
                "sections": [
                    "Burns",
                    "Frostbite and fingers",
                    "Drugs, liver, kidneys",
                    "Fainting",
                    "Blood for transfusion",
                ],
            },
            {"label": "Settings and start", "sections": ["Settings", "Where to start"]},
        ],
    },
]


def relabel_groups(groups, labels):
    if len(groups) != len(labels):
        raise SystemExit(f"pl tab labels {len(labels)} != groups {len(groups)}")
    return [{"label": label, "sections": group["sections"]} for group, label in zip(groups, labels)]


PL_BY_SLUG = {
    "diy-deep-cycle-batteries": {
        "source": SRC / "diy-deep-cycle-batteries.pl.md",
        "title": "DIY Deep Cycle Batteries: przepisy",
        "description": "Przepisy moda Croc's DIY Deep Cycle Batteries: nowe akumulatory, naprawy i przewód elektryczny.",
        "intro": "Przepisy moda Croc's DIY Deep Cycle Batteries: nowe akumulatory, naprawy i przewód elektryczny.",
        "groups": [
            {"label": "Przegląd", "sections": ["Umiejętność i stan", "Jak wytwarzać"]},
            {
                "label": "Przepisy wytwarzania",
                "sections": [
                    "Make 400Ah Deep Cycle Battery",
                    "Make 200Ah Deep Cycle Battery",
                    "Make Sport Car Battery",
                    "Make Heavy-Duty Car Battery",
                    "Make Standard Car Battery",
                ],
            },
            {
                "label": "Naprawy",
                "sections": [
                    "Repair Deep Cycle Battery (Full)",
                    "Light Repair Deep Cycle Battery",
                    "Naprawy akumulatorów samochodowych",
                ],
            },
            {
                "label": "Przewód elektryczny",
                "sections": [
                    "Make Electrical Wire from Rubber Gloves",
                    "Put Wire in Roasting Pan",
                    "Take Electrical Wire from Pan",
                ],
            },
        ],
    },
    "animal-tracking-overhaul": {
        "source": SRC / "animal-tracking-overhaul.pl.md",
        "title": "Animal Tracking Overhaul",
        "description": "Przeszukuj lasy i pola w poszukiwaniu Wild Dung i idź za zapachem do pobliskiego zwierzęcia.",
        "intro": "Przeszukuj lasy i pola w poszukiwaniu dzikiego łajna (Wild Dung). Podniesienie go podczas zbieractwa umieszcza w pobliżu jedno zwierzę, a twoja postać mówi, w którą stronę ono jest. To zwykłe zwierzę z podstawowej gry, poza miejscami, gdzie zwykle żyją stada i nory.",
        "strip_first_paragraph": True,
        "groups": [
            {"label": "Przegląd", "sections": ["Mod", "Jak działa znalezisko"]},
            {"label": "Zwierzęta", "sections": ["Zwierzęta"]},
            {"label": "Piaskownica", "sections": ["Piaskownica"]},
            {"label": "Porady", "sections": ["Jeśli komunikat się nie pojawia", "Krótki start"]},
        ],
    },
    "companion-dogs": {
        "source": SRC / "companion-dogs.pl.md",
        "title": "Companion Dogs",
        "description": "Oswajanie, opieka, polecenia, rasy i opieka weterynaryjna w Companion Dogs i paczkach ras.",
        "intro": "Oswajanie, opieka, polecenia, rasy i opieka weterynaryjna twoich psów.",
        "groups": [
            {"label": "Przegląd", "sections": ["Mody", "Jak zdobyć psa"]},
            {"label": "Opieka i polecenia", "sections": ["Codzienna opieka", "Polecenia", "Umiejętności"]},
            {"label": "Rasy i rozmnażanie", "sections": ["Rasy", "Wilki", "Rozmnażanie", "Ekwipunek"]},
            {"label": "Opieka weterynaryjna", "sections": ["Opieka weterynaryjna"]},
            {"label": "Piaskownica i start", "sections": ["Piaskownica", "Krótki start"]},
        ],
    },
    "rv-interior-rules": {
        "source": SRC / "rv-interior-rules.pl.md",
        "title": "Zasady wnętrz RV: dodawanie pomieszczenia do auta lub ciężarówki",
        "description": "Jak wnętrza RV są przypinane do aut i ciężarówek i co może zmienić admin.",
        "intro": "Jak wnętrza RV są przypinane do aut i ciężarówek i co może zmienić admin.",
        "groups": [
            {"label": "Przegląd", "sections": ["Co może dostać wnętrze"]},
            {"label": "Konfiguracja", "sections": ["Kolejność ładowania i linie serwera", "Jak pomieszczenie zostaje przypięte"]},
            {"label": "Pojazdy", "sections": ["Pojazdy z wnętrzem"]},
            {
                "label": "Admin",
                "sections": [
                    "Co może zrobić admin",
                    "Lista kontrolna admina dla nowego auta lub ciężarówki",
                    "Źródła",
                ],
            },
        ],
    },
    "vanilla-foods-expanded": {
        "source": SRC / "vanilla-foods-expanded.pl.md",
        "title": "Vanilla Foods Expanded",
        "description": "Wszystkie przepisy, które dodaje Vanilla Foods Expanded, od zakwasu i sera po piwo i wino.",
        "intro": "Wszystkie przepisy, które dodaje mod, od zakwasu i sera po piwo i wino.",
    },
    "wounds-overhaul": {
        "source": SRC / "wounds-overhaul.pl.md",
        "title": "Wounds Overhaul",
        "description": "Sepsa, krwotok, złamania, szwy i oparzenia oraz jak je leczyć.",
        "intro": "Sepsa, krwotok, złamania, szwy i oparzenia oraz jak je leczyć.",
        "groups": [
            {
                "label": "Przegląd",
                "sections": [
                    "Co jest włączone od razu",
                    "Jak patrzeć i leczyć",
                    "Gdzie to leży",
                ],
            },
            {"label": "Krwotok i sepsa", "sections": ["Krwotok", "Sepsa"]},
            {"label": "Urazy", "sections": ["Złamania", "Szycie, szkło i kula"]},
            {
                "label": "Oparzenia, odmrożenia i inne",
                "sections": [
                    "Oparzenia",
                    "Odmrożenia i palce",
                    "Leki, wątroba, nerki",
                    "Omdlenie",
                    "Krew do przetoczenia",
                ],
            },
            {"label": "Ustawienia i start", "sections": ["Ustawienia", "Od czego zacząć"]},
        ],
    },
}

for _page in PAGES:
    _pl = dict(PL_BY_SLUG[_page["slug"]])
    if _page["slug"] == "vanilla-foods-expanded":
        _pl["groups"] = relabel_groups(
            _page["groups"],
            ["Przegląd", "Gotowanie", "Pieczenie i nabiał", "Napoje i fermentacja", "Pozostałe przepisy"],
        )
    _page["pl"] = _pl

PL_PUBLISHED = {
    "2026-11-11": "11 listopada 2026",
    "2026-12-28": "28 grudnia 2026",
    "2026-11-15": "15 listopada 2026",
    "2026-10-04": "4 października 2026",
    "2026-12-19": "19 grudnia 2026",
}

PROMO = """    <div class="promo-bar">
      <div class="promo-copy">
        <span class="promo-badge">Free Wiki</span>
        <strong>CrocProPlayer</strong>
        <span class="muted">Project Zomboid Build 42 streams, deep-dive testing &amp; custom Steam Workshop mods.</span>
      </div>
      <div class="promo-links">
        <a class="promo-btn twitch" href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11.571 4.714h1.715v5.143H11.57zm4.715 0H18v5.143h-1.714zM6 0L1.714 4.286v15.428h5.143V24l4.286-4.286h3.428L22.286 12V0zm14.571 11.143l-3.428 3.428h-3.429l-3 3v-3H6.857V1.714h13.714Z"/></svg>
          Watch on Twitch
        </a>
        <a class="promo-btn steam" href="https://steamcommunity.com/id/croc7047/myworkshopfiles?appid=108600" target="_blank" rel="noopener noreferrer">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11.979 0C5.678 0 .511 4.86.022 11.037l6.432 2.658a3.387 3.387 0 0 1 1.912-.59c.064 0 .127.003.19.008l2.861-4.142V8.91a4.528 4.528 0 0 1 4.524-4.524c2.494 0 4.524 2.031 4.524 4.527s-2.03 4.525-4.524 4.525h-.105l-4.076 2.911c0 .052.004.105.004.159 0 1.875-1.515 3.396-3.39 3.396a3.406 3.406 0 0 1-3.362-2.852L.436 15.172A11.981 11.981 0 0 0 11.979 24c6.627 0 11.999-5.373 11.999-12S18.606 0 11.979 0zM7.54 18.21l-1.473-.61a2.54 2.54 0 0 0 4.888-.935 2.545 2.545 0 0 0-2.54-2.541c-.288 0-.564.05-.823.137l1.522.63a1.87 1.87 0 0 1-1.43 3.457l-.144-.138zm8.4-6.774a3.02 3.02 0 0 0 3.018-3.018 3.02 3.02 0 0 0-3.018-3.018 3.02 3.02 0 0 0-3.018 3.018 3.02 3.02 0 0 0 3.018 3.018zm0-4.53a1.514 1.514 0 0 1 1.513 1.512 1.514 1.514 0 0 1-1.513 1.513 1.514 1.514 0 0 1-1.512-1.513 1.514 1.514 0 0 1 1.512-1.512z"/></svg>
          PZ Workshop Mods
        </a>
      </div>
    </div>
"""

PROMO_PL = """    <div class="promo-bar">
      <div class="promo-copy">
        <span class="promo-badge">Darmowe wiki</span>
        <strong>CrocProPlayer</strong>
        <span class="muted">Transmisje Project Zomboid Build 42, szczegółowe testy i własne mody w Steam Workshop.</span>
      </div>
      <div class="promo-links">
        <a class="promo-btn twitch" href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11.571 4.714h1.715v5.143H11.57zm4.715 0H18v5.143h-1.714zM6 0L1.714 4.286v15.428h5.143V24l4.286-4.286h3.428L22.286 12V0zm14.571 11.143l-3.428 3.428h-3.429l-3 3v-3H6.857V1.714h13.714Z"/></svg>
          Oglądaj na Twitchu
        </a>
        <a class="promo-btn steam" href="https://steamcommunity.com/id/croc7047/myworkshopfiles?appid=108600" target="_blank" rel="noopener noreferrer">
          <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11.979 0C5.678 0 .511 4.86.022 11.037l6.432 2.658a3.387 3.387 0 0 1 1.912-.59c.064 0 .127.003.19.008l2.861-4.142V8.91a4.528 4.528 0 0 1 4.524-4.524c2.494 0 4.524 2.031 4.524 4.527s-2.03 4.525-4.524 4.525h-.105l-4.076 2.911c0 .052.004.105.004.159 0 1.875-1.515 3.396-3.39 3.396a3.406 3.406 0 0 1-3.362-2.852L.436 15.172A11.981 11.981 0 0 0 11.979 24c6.627 0 11.999-5.373 11.999-12S18.606 0 11.979 0zM7.54 18.21l-1.473-.61a2.54 2.54 0 0 0 4.888-.935 2.545 2.545 0 0 0-2.54-2.541c-.288 0-.564.05-.823.137l1.522.63a1.87 1.87 0 0 1-1.43 3.457l-.144-.138zm8.4-6.774a3.02 3.02 0 0 0 3.018-3.018 3.02 3.02 0 0 0-3.018-3.018 3.02 3.02 0 0 0-3.018 3.018 3.02 3.02 0 0 0 3.018 3.018zm0-4.53a1.514 1.514 0 0 1 1.513 1.512 1.514 1.514 0 0 1-1.513 1.513 1.514 1.514 0 0 1-1.512-1.513 1.514 1.514 0 0 1 1.512-1.512z"/></svg>
          Mody PZ w Workshopie
        </a>
      </div>
    </div>
"""

PAGE_JS = r"""<script>
(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll(".tab-btn"));
  var views = Array.prototype.slice.call(document.querySelectorAll("main .view"));
  function viewFor(id) {
    var el = document.getElementById(id);
    if (!el) return null;
    if (el.classList.contains("view")) return el;
    return el.closest ? el.closest(".view") : null;
  }
  function activate(view, hash, scroll) {
    if (!view) return;
    var tabId = view.getAttribute("data-view");
    tabs.forEach(function (btn) {
      var on = btn.getAttribute("data-tab") === tabId;
      btn.classList.toggle("active", on);
      btn.setAttribute("aria-selected", on ? "true" : "false");
    });
    views.forEach(function (item) {
      item.classList.toggle("active", item === view);
    });
    if (hash) {
      var next = "#" + hash;
      if (location.hash !== next) history.replaceState(null, "", next);
    }
    if (scroll) {
      var target = document.getElementById(hash);
      if (target) scrollToEl(target);
    }
  }
  function scrollToEl(el) {
    if (!el) return;
    var bar = document.querySelector(".topbar");
    var offset = bar ? bar.getBoundingClientRect().height + 8 : 0;
    var top = el.getBoundingClientRect().top + window.pageYOffset - offset;
    window.scrollTo(0, Math.max(0, top));
  }
  function setOpen(item, open) {
    item.classList.toggle("open", open);
    var head = item.querySelector(".wiki-head");
    if (head) head.setAttribute("aria-expanded", open ? "true" : "false");
  }
  tabs.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var view = document.getElementById("view-" + btn.getAttribute("data-tab"));
      if (document.body.classList.contains("searching")) {
        if (!view || !view.classList.contains("has-match")) return;
        scrollToEl(view.querySelector(".search-group"));
        return;
      }
      clearSearch();
      var heading = view ? view.querySelector(".card-title") : null;
      var hash = heading && heading.id ? heading.id : btn.getAttribute("data-tab");
      activate(view, hash, false);
    });
  });
  function revealTarget(el) {
    if (!el) return;
    var item = el.closest ? el.closest(".wiki-item") : null;
    if (item) setOpen(item, true);
  }
  function openHash(scroll) {
    if (!location.hash || location.hash.length < 2) return;
    clearSearch();
    var id = decodeURIComponent(location.hash.slice(1));
    var el = document.getElementById(id);
    var view = viewFor(id);
    if (!view) return;
    revealTarget(el);
    activate(view, id, scroll);
  }
  document.addEventListener("click", function (event) {
    var head = event.target.closest ? event.target.closest("button.wiki-head") : null;
    if (head) {
      var item = head.closest(".wiki-item");
      if (item) setOpen(item, !item.classList.contains("open"));
      return;
    }
    var anchor = event.target.closest ? event.target.closest("a[href^='#']") : null;
    if (!anchor) return;
    var id = decodeURIComponent(anchor.getAttribute("href").slice(1));
    if (!viewFor(id)) return;
    if (document.body.classList.contains("searching") && anchor.closest(".section-nav")) {
      event.preventDefault();
      var section = document.getElementById(id);
      var group = viewFor(id);
      if (!section || !group || !group.classList.contains("has-match")) return;
      if (section.closest(".wiki-miss")) return;
      revealTarget(section);
      scrollToEl(section);
      return;
    }
    event.preventDefault();
    clearSearch();
    revealTarget(document.getElementById(id));
    activate(viewFor(id), id, true);
  });
  openHash(true);
  window.addEventListener("hashchange", function () { openHash(true); });

  function cellText(row, index) {
    var cell = row.cells[index];
    return cell ? cell.textContent.replace(/\s+/g, " ").trim() : "";
  }
  document.querySelectorAll("th.sortable").forEach(function (th) {
    th.addEventListener("click", function () {
      var table = th.closest("table");
      var tbody = table && table.tBodies[0];
      if (!tbody) return;
      var index = th.cellIndex;
      var rows = Array.prototype.slice.call(tbody.rows);
      var numeric = rows.length > 0 && rows.every(function (row) {
        return /^-?\d+(?:\.\d+)?$/.test(cellText(row, index));
      });
      var desc = th.classList.contains("sort-asc");
      table.querySelectorAll("th.sortable").forEach(function (other) {
        other.classList.remove("sort-asc", "sort-desc");
        other.removeAttribute("aria-sort");
        var arrow = other.querySelector(".sort-arrow");
        if (arrow) arrow.textContent = "";
      });
      th.classList.add(desc ? "sort-desc" : "sort-asc");
      th.setAttribute("aria-sort", desc ? "descending" : "ascending");
      var mark = th.querySelector(".sort-arrow");
      if (mark) mark.textContent = desc ? "\u25bc" : "\u25b2";
      rows.sort(function (a, b) {
        var av = cellText(a, index);
        var bv = cellText(b, index);
        if (numeric) {
          var an = parseFloat(av);
          var bn = parseFloat(bv);
          return desc ? bn - an : an - bn;
        }
        var cmp = av.localeCompare(bv, undefined, { sensitivity: "base" });
        return desc ? -cmp : cmp;
      });
      rows.forEach(function (row) { tbody.appendChild(row); });
    });
  });

  function foldText(value) {
    return value.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
  }
  function stemsOf(word) {
    var list = [word];
    function add(stem) {
      if (stem && stem.length >= 3 && list.indexOf(stem) === -1) list.push(stem);
    }
    if (word.length >= 5 && word.slice(-3) === "ies") add(word.slice(0, -3) + "y");
    if (word.length >= 4 && word.slice(-2) === "es") add(word.slice(0, -2));
    if (word.length >= 4 && word.slice(-1) === "s" && word.slice(-2) !== "ss") add(word.slice(0, -1));
    if (word.length >= 4 && word.slice(-1) === "y" && "aeiou".indexOf(word.charAt(word.length - 2)) === -1) {
      add(word.slice(0, -1) + "ies");
    }
    return list;
  }
  function queryWords(raw) {
    var folded = foldText(raw.trim());
    if (!folded) return [];
    return folded.split(/\s+/).filter(Boolean);
  }
  function textMatches(text, words) {
    if (!words.length) return true;
    var folded = foldText(text);
    for (var i = 0; i < words.length; i++) {
      var stems = stemsOf(words[i]);
      var ok = false;
      for (var j = 0; j < stems.length; j++) {
        if (folded.indexOf(stems[j]) !== -1) { ok = true; break; }
      }
      if (!ok) return false;
    }
    return true;
  }
  function foldMap(text) {
    var folded = "";
    var map = [];
    var i = 0;
    while (i < text.length) {
      var cp = text.codePointAt(i);
      var ch = String.fromCodePoint(cp);
      var nfd = ch.normalize("NFD");
      var j = 0;
      while (j < nfd.length) {
        var dcp = nfd.codePointAt(j);
        var piece = String.fromCodePoint(dcp);
        if (!/\p{M}/u.test(piece)) {
          folded += piece.toLowerCase();
          map.push(i);
        }
        j += dcp > 65535 ? 2 : 1;
      }
      i += cp > 65535 ? 2 : 1;
    }
    return { folded: folded, map: map };
  }
  function matchRanges(text, words) {
    var fm = foldMap(text);
    var ranges = [];
    words.forEach(function (word) {
      stemsOf(word).forEach(function (stem) {
        var from = 0;
        while (stem && from < fm.folded.length) {
          var at = fm.folded.indexOf(stem, from);
          if (at < 0) break;
          var start = fm.map[at];
          var last = fm.map[at + stem.length - 1];
          var endCp = text.codePointAt(last);
          var end = last + (endCp > 65535 ? 2 : 1);
          ranges.push([start, end]);
          from = at + stem.length;
        }
      });
    });
    ranges.sort(function (a, b) { return a[0] - b[0] || b[1] - a[1]; });
    var merged = [];
    ranges.forEach(function (range) {
      if (!merged.length || range[0] >= merged[merged.length - 1][1]) merged.push(range);
      else if (range[1] > merged[merged.length - 1][1]) merged[merged.length - 1][1] = range[1];
    });
    return merged;
  }
  function clearMarks(scope) {
    (scope || document).querySelectorAll("mark.hl").forEach(function (mark) {
      var parent = mark.parentNode;
      while (mark.firstChild) parent.insertBefore(mark.firstChild, mark);
      parent.removeChild(mark);
      parent.normalize();
    });
  }
  function paintText(node, words) {
    var text = node.nodeValue;
    var ranges = matchRanges(text, words);
    if (!ranges.length) return;
    var frag = document.createDocumentFragment();
    var cursor = 0;
    ranges.forEach(function (range) {
      if (range[0] > cursor) frag.appendChild(document.createTextNode(text.slice(cursor, range[0])));
      var mark = document.createElement("mark");
      mark.className = "hl";
      mark.textContent = text.slice(range[0], range[1]);
      frag.appendChild(mark);
      cursor = range[1];
    });
    if (cursor < text.length) frag.appendChild(document.createTextNode(text.slice(cursor)));
    node.parentNode.replaceChild(frag, node);
  }
  function highlightWithin(root, words) {
    if (!root || !words.length) return;
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, {
      acceptNode: function (node) {
        if (!node.nodeValue || !/\S/.test(node.nodeValue)) return NodeFilter.FILTER_REJECT;
        var parent = node.parentNode;
        if (!parent || !parent.closest) return NodeFilter.FILTER_REJECT;
        var tag = parent.tagName;
        if (tag === "SCRIPT" || tag === "STYLE" || tag === "TEXTAREA" || tag === "INPUT") return NodeFilter.FILTER_REJECT;
        if (parent.closest("mark")) return NodeFilter.FILTER_REJECT;
        if (parent.closest(".wiki-miss")) return NodeFilter.FILTER_REJECT;
        return NodeFilter.FILTER_ACCEPT;
      }
    });
    var nodes = [];
    while (walker.nextNode()) nodes.push(walker.currentNode);
    nodes.forEach(function (node) { paintText(node, words); });
  }
  function clearMisses(scope) {
    (scope || document).querySelectorAll(".wiki-miss").forEach(function (el) {
      el.classList.remove("wiki-miss");
    });
  }
  function entryNodes(scope) {
    var out = [];
    scope.querySelectorAll(".wiki-item, p, li, pre, tbody tr").forEach(function (el) {
      if (el.closest(".column-guide")) return;
      if (el.classList.contains("wiki-item")) { out.push(el); return; }
      if (el.closest(".wiki-item")) return;
      if (el.tagName === "TR") {
        if (el.closest("thead")) return;
        out.push(el);
        return;
      }
      if (el.closest("table")) return;
      if (el.tagName === "P" && el.closest("li")) return;
      out.push(el);
    });
    return out;
  }
  function byPosition(a, b) {
    if (a === b) return 0;
    var pos = a.compareDocumentPosition(b);
    if (pos & Node.DOCUMENT_POSITION_FOLLOWING) return -1;
    if (pos & Node.DOCUMENT_POSITION_PRECEDING) return 1;
    return 0;
  }

  document.querySelectorAll(".table-filter").forEach(function (field) {
    field.addEventListener("input", function () {
      var bar = field.closest(".controls-bar");
      var wrap = bar ? bar.nextElementSibling : null;
      var table = wrap ? wrap.querySelector("table") : null;
      if (!table || !table.tBodies[0]) return;
      var words = queryWords(field.value);
      Array.prototype.forEach.call(table.tBodies[0].rows, function (row) {
        row.hidden = words.length > 0 && !textMatches(row.textContent, words);
      });
    });
  });

  var input = document.getElementById("wiki-search");
  var count = document.getElementById("wiki-search-count");
  var savedOpen = null;
  var savedViewId = null;
  function removeSearchChrome() {
    document.querySelectorAll(".search-group").forEach(function (el) { el.remove(); });
    document.querySelectorAll(".wiki-hit").forEach(function (el) { el.classList.remove("wiki-hit"); });
    document.querySelectorAll(".tab-count").forEach(function (el) { el.remove(); });
    tabs.forEach(function (btn) { btn.classList.remove("tab-empty"); });
  }
  function tabTitle(btn) {
    var text = "";
    Array.prototype.forEach.call(btn.childNodes, function (node) {
      if (node.nodeType === Node.TEXT_NODE) text += node.nodeValue;
    });
    return text.replace(/^\s*\d+\.\s*/, "").trim();
  }
  function isRendered(el) {
    if (!el || !el.isConnected) return false;
    if (el.getClientRects().length === 0) return false;
    if (typeof el.checkVisibility === "function" && !el.checkVisibility({ checkVisibilityCSS: true })) return false;
    return true;
  }
  function outermostOf(list) {
    return list.filter(function (el) {
      return !list.some(function (other) { return other !== el && other.contains(el); });
    });
  }
  function restoreSearchState() {
    removeSearchChrome();
    clearMarks(document);
    clearMisses(document);
    if (savedOpen) {
      savedOpen.forEach(function (open, item) { setOpen(item, open); });
      savedOpen = null;
    }
    if (savedViewId) {
      var previous = document.getElementById(savedViewId);
      savedViewId = null;
      if (previous) activate(previous, null, false);
    }
  }
  function applySearch() {
    var words = queryWords(input.value);
    removeSearchChrome();
    clearMarks(document);
    clearMisses(document);
    views.forEach(function (view) { view.classList.remove("has-match"); });
    if (!words.length) {
      document.body.classList.remove("searching");
      restoreSearchState();
      count.textContent = "";
      return;
    }
    if (!savedOpen) {
      savedOpen = new Map();
      document.querySelectorAll(".wiki-item").forEach(function (item) {
        savedOpen.set(item, item.classList.contains("open"));
      });
      var activeNow = document.querySelector("main .view.active");
      savedViewId = activeNow ? activeNow.id : null;
    }
    var pending = new Map();
    views.forEach(function (view) {
      var bucket = [];
      view.querySelectorAll(".card").forEach(function (card) {
        var entries = entryNodes(card);
        var subheads = Array.prototype.filter.call(card.querySelectorAll("h3, h4"), function (el) {
          return !el.closest(".wiki-item");
        });
        var title = card.querySelector("h2.card-title, h3.card-title");
        var shownHeads = new Set();
        var matchingEntries = [];
        entries.forEach(function (entry) {
          var ok = textMatches(entry.textContent, words);
          entry.classList.toggle("wiki-miss", !ok);
          if (!ok) return;
          matchingEntries.push(entry);
          if (entry.classList.contains("wiki-item")) setOpen(entry, true);
        });
        var countedEntries = outermostOf(matchingEntries);
        var ordered = subheads.map(function (el) { return { kind: "h", el: el, hit: false }; });
        entries.forEach(function (el) {
          if (!el.classList.contains("wiki-miss")) ordered.push({ kind: "e", el: el });
        });
        ordered.sort(function (a, b) { return byPosition(a.el, b.el); });
        var stack = [];
        ordered.forEach(function (node) {
          if (node.kind === "h") {
            var level = parseInt(node.el.tagName.slice(1), 10);
            while (stack.length && stack[stack.length - 1].level >= level) stack.pop();
            node.self = textMatches(node.el.textContent, words);
            stack.push({ level: level, node: node });
            if (node.self) shownHeads.add(node.el);
          } else {
            stack.forEach(function (item) { item.node.hit = true; shownHeads.add(item.node.el); });
          }
        });
        subheads.forEach(function (head) {
          var keep = shownHeads.has(head);
          head.classList.toggle("wiki-miss", !keep);
          if (keep && textMatches(head.textContent, words) && entries.every(function (entry) {
            return entry.classList.contains("wiki-miss") || byPosition(entry, head) < 0;
          }) && !countedEntries.some(function (entry) { return entry.contains(head); })) {
            countedEntries.push(head);
          }
        });
        card.querySelectorAll(".table-wrap").forEach(function (wrap) {
          var rows = wrap.querySelectorAll("tbody tr");
          var anyRow = false;
          rows.forEach(function (row) {
            if (!row.classList.contains("wiki-miss")) anyRow = true;
          });
          if (!rows.length) anyRow = textMatches(wrap.textContent, words);
          wrap.classList.toggle("wiki-miss", !anyRow);
          var bar = wrap.previousElementSibling;
          if (bar && bar.classList.contains("controls-bar")) bar.classList.toggle("wiki-miss", !anyRow);
          var guide = wrap.nextElementSibling;
          if (guide && guide.classList.contains("column-guide")) guide.classList.toggle("wiki-miss", !anyRow);
        });
        var keepCard = entries.some(function (entry) { return !entry.classList.contains("wiki-miss"); });
        subheads.forEach(function (head) {
          if (!head.classList.contains("wiki-miss")) keepCard = true;
        });
        if (title) {
          var titleHit = textMatches(title.textContent, words);
          title.classList.toggle("wiki-miss", !(titleHit || keepCard));
          if (titleHit && !keepCard) countedEntries.push(title);
          if (titleHit) keepCard = true;
        }
        countedEntries.forEach(function (el) { bucket.push(el); });
        card.classList.toggle("wiki-miss", !keepCard);
        if (keepCard) {
          if (title && !title.classList.contains("wiki-miss")) highlightWithin(title, words);
          entries.forEach(function (entry) {
            if (!entry.classList.contains("wiki-miss")) highlightWithin(entry, words);
          });
          subheads.forEach(function (head) {
            if (!head.classList.contains("wiki-miss")) highlightWithin(head, words);
          });
        }
      });
      view.querySelectorAll(".section-nav a").forEach(function (link) {
        var id = decodeURIComponent((link.getAttribute("href") || "").slice(1));
        var target = id ? document.getElementById(id) : null;
        var miss = !target || !!target.closest(".wiki-miss");
        link.classList.toggle("wiki-miss", miss);
      });
      var nav = view.querySelector(".section-nav");
      if (nav) {
        var live = nav.querySelector("a:not(.wiki-miss)");
        nav.classList.toggle("wiki-miss", !live);
      }
      var viewHit = false;
      view.querySelectorAll(".card").forEach(function (card) {
        if (!card.classList.contains("wiki-miss")) viewHit = true;
      });
      view.classList.toggle("has-match", viewHit);
      pending.set(view, bucket);
    });
    var steam = document.querySelector(".wiki-steam");
    if (steam) {
      var steamHit = textMatches(steam.textContent, words);
      steam.classList.toggle("wiki-miss", !steamHit);
      if (steamHit) highlightWithin(steam, words);
    }
    document.body.classList.add("searching");
    var total = 0;
    views.forEach(function (view) {
      var seen = [];
      (pending.get(view) || []).forEach(function (el) {
        if (seen.indexOf(el) !== -1) return;
        if (seen.some(function (other) { return other.contains(el); })) return;
        if (!isRendered(el)) return;
        seen.push(el);
      });
      var btn = null;
      tabs.forEach(function (tab) {
        if (tab.getAttribute("data-tab") === view.getAttribute("data-view")) btn = tab;
      });
      if (!seen.length) view.classList.remove("has-match");
      else view.classList.add("has-match");
      seen.forEach(function (el) { el.classList.add("wiki-hit"); });
      if (seen.length) {
        var header = document.createElement("div");
        header.className = "search-group";
        var label = btn ? tabTitle(btn) : "";
        header.textContent = label + ": " + seen.length + (seen.length === 1 ? " result" : " results");
        view.insertBefore(header, view.firstChild);
      }
      if (btn) {
        var span = document.createElement("span");
        span.className = "tab-count";
        span.textContent = " (" + seen.length + ")";
        btn.appendChild(span);
        btn.classList.toggle("tab-empty", seen.length === 0);
      }
      total += seen.length;
    });
    if (steam && !steam.classList.contains("wiki-miss") && isRendered(steam)) {
      steam.classList.add("wiki-hit");
      total += 1;
    }
    var active = document.querySelector("main .view.active");
    if (active && !active.classList.contains("has-match")) {
      var first = null;
      views.some(function (view) {
        if (view.classList.contains("has-match")) { first = view; return true; }
        return false;
      });
      if (first) activate(first, null, false);
    }
    count.textContent = total === 0 ? "No results" : (total + (total === 1 ? " result" : " results"));
  }
  function clearSearch() {
    if (!input || !input.value.trim()) return;
    input.value = "";
    applySearch();
  }
  input.addEventListener("input", applySearch);

  var expand = document.getElementById("wiki-expand");
  var collapse = document.getElementById("wiki-collapse");
  if (expand) {
    expand.addEventListener("click", function () {
      document.querySelectorAll(".wiki-item").forEach(function (item) { setOpen(item, true); });
    });
  }
  if (collapse) {
    collapse.addEventListener("click", function () {
      document.querySelectorAll(".wiki-item").forEach(function (item) { setOpen(item, false); });
    });
  }
})();
</script>
"""


def _replace_once(text, old, new, label):
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"page js {label}: expected 1 match, found {count}")
    return text.replace(old, new, 1)


RV_VEHICLE_FILTER_JS = """
  function rvRefreshVehicleCount() {
    var table = document.getElementById("rv-vehicles");
    var countEl = document.getElementById("rv-vehicle-count");
    if (!table || !table.tBodies[0] || !countEl) return;
    var total = table.tBodies[0].rows.length;
    var shown = 0;
    Array.prototype.forEach.call(table.tBodies[0].rows, function (row) {
      if (row.hidden || row.classList.contains("wiki-miss")) return;
      shown++;
    });
    countEl.textContent = shown + " of " + total + " vehicles";
  }
  var rvAuthorFilter = "all";
  var rvSizeFilter = "all";
  function rvApplyVehicleFilters() {
    var table = document.getElementById("rv-vehicles");
    if (!table || !table.tBodies[0]) return;
    Array.prototype.forEach.call(table.tBodies[0].rows, function (row) {
      var author = row.getAttribute("data-author");
      var authorOk = rvAuthorFilter === "all"
        || (rvAuthorFilter === "other" && author !== "The Indie Stone" && author !== "KI5")
        || author === rvAuthorFilter;
      var sizeOk = rvSizeFilter === "all" || row.getAttribute("data-size") === rvSizeFilter;
      row.hidden = !(authorOk && sizeOk);
    });
  }
  function rvPressChips(selector, chosen) {
    document.querySelectorAll(selector).forEach(function (other) {
      var on = other === chosen;
      other.classList.toggle("active", on);
      other.setAttribute("aria-pressed", on ? "true" : "false");
    });
  }
  document.querySelectorAll("[data-rv-author]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      rvAuthorFilter = btn.getAttribute("data-rv-author");
      rvPressChips("[data-rv-author]", btn);
      rvApplyVehicleFilters();
      applySearch();
    });
  });
  document.querySelectorAll("[data-rv-size]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      rvSizeFilter = btn.getAttribute("data-rv-size");
      rvPressChips("[data-rv-size]", btn);
      rvApplyVehicleFilters();
      applySearch();
    });
  });
"""


def rv_interior_page_js(script):
    script = _replace_once(
        script,
        'return value.normalize("NFD").replace(/\\p{M}/gu, "").toLowerCase();',
        'return rvFoldDims(value.normalize("NFD").replace(/\\p{M}/gu, "").toLowerCase()).replace(/[^\\p{L}\\p{N}\\s]+/gu, "");',
        "rv foldText",
    )
    script = _replace_once(
        script,
        "  function foldText(value) {",
        """  function rvFoldDims(value) {
    return value.replace(/(\\d)\\s*[x\\u00d7]\\s*(?=\\d)/g, "$1x");
  }
  function foldText(value) {""",
        "rv dim helper",
    )
    script = _replace_once(
        script,
        """  function foldMap(text) {
    var folded = "";
    var map = [];
    var i = 0;
    while (i < text.length) {
      var cp = text.codePointAt(i);
      var ch = String.fromCodePoint(cp);
      var nfd = ch.normalize("NFD");
      var j = 0;
      while (j < nfd.length) {
        var dcp = nfd.codePointAt(j);
        var piece = String.fromCodePoint(dcp);
        if (!/\\p{M}/u.test(piece)) {
          folded += piece.toLowerCase();
          map.push(i);
        }
        j += dcp > 65535 ? 2 : 1;
      }
      i += cp > 65535 ? 2 : 1;
    }
    return { folded: folded, map: map };
  }""",
        """  function foldMap(text) {
    var lowered = "";
    var origin = [];
    var i = 0;
    while (i < text.length) {
      var cp = text.codePointAt(i);
      var ch = String.fromCodePoint(cp);
      var nfd = ch.normalize("NFD");
      var j = 0;
      while (j < nfd.length) {
        var dcp = nfd.codePointAt(j);
        var piece = String.fromCodePoint(dcp);
        if (!/\\p{M}/u.test(piece)) {
          var low = piece.toLowerCase();
          var u = 0;
          while (u < low.length) {
            lowered += low.charAt(u);
            origin.push(i);
            u += 1;
          }
        }
        j += dcp > 65535 ? 2 : 1;
      }
      i += cp > 65535 ? 2 : 1;
    }
    var dimText = "";
    var dimOrigin = [];
    var re = /(\\d)\\s*[x\\u00d7]\\s*(?=\\d)/g;
    var last = 0;
    var match;
    while ((match = re.exec(lowered)) !== null) {
      var p = last;
      while (p < match.index) {
        dimText += lowered.charAt(p);
        dimOrigin.push(origin[p]);
        p += 1;
      }
      dimText += match[1];
      dimOrigin.push(origin[match.index]);
      var rel = lowered.slice(match.index).search(/[x\\u00d7]/);
      var xPos = match.index + rel;
      dimText += "x";
      dimOrigin.push(origin[xPos]);
      last = re.lastIndex;
    }
    var q = last;
    while (q < lowered.length) {
      dimText += lowered.charAt(q);
      dimOrigin.push(origin[q]);
      q += 1;
    }
    var folded = "";
    var map = [];
    var k = 0;
    while (k < dimText.length) {
      var outCh = dimText.charAt(k);
      if (!/[^\\p{L}\\p{N}\\s]/u.test(outCh)) {
        folded += outCh;
        map.push(dimOrigin[k]);
      }
      k += 1;
    }
    return { folded: folded, map: map };
  }""",
        "rv foldMap",
    )
    script = _replace_once(
        script,
        """      rows.sort(function (a, b) {
        var av = cellText(a, index);
        var bv = cellText(b, index);
        if (numeric) {
          var an = parseFloat(av);
          var bn = parseFloat(bv);
          return desc ? bn - an : an - bn;
        }
        var cmp = av.localeCompare(bv, undefined, { sensitivity: "base" });
        return desc ? -cmp : cmp;
      });""",
        """      rows.sort(function (a, b) {
        if (table.id === "rv-vehicles" && th.getAttribute("data-sort") === "size") {
          var aa = parseFloat(a.getAttribute("data-area")) || 0;
          var ba = parseFloat(b.getAttribute("data-area")) || 0;
          if (aa !== ba) return desc ? ba - aa : aa - ba;
          var aw = parseFloat(a.getAttribute("data-width")) || 0;
          var bw = parseFloat(b.getAttribute("data-width")) || 0;
          if (aw !== bw) return desc ? bw - aw : aw - bw;
          var cmpName = cellText(a, 0).localeCompare(cellText(b, 0), undefined, { sensitivity: "base" });
          return desc ? -cmpName : cmpName;
        }
        var av = cellText(a, index);
        var bv = cellText(b, index);
        if (numeric) {
          var an = parseFloat(av);
          var bn = parseFloat(bv);
          return desc ? bn - an : an - bn;
        }
        var cmp = av.localeCompare(bv, undefined, { sensitivity: "base" });
        return desc ? -cmp : cmp;
      });""",
        "rv size sort",
    )
    script = _replace_once(
        script,
        """      if (el.closest(".column-guide")) return;""",
        """      if (el.closest(".column-guide")) return;
      if (el.id === "rv-vehicle-count") return;""",
        "rv count entry",
    )
    script = _replace_once(
        script,
        """          var ok = textMatches(entry.textContent, words);
          entry.classList.toggle("wiki-miss", !ok);""",
        """          var ok = textMatches(entry.textContent, words);
          if (entry.hidden) ok = false;
          entry.classList.toggle("wiki-miss", !ok);""",
        "rv hidden rows",
    )
    script = _replace_once(
        script,
        """      count.textContent = "";
      return;""",
        """      count.textContent = "";
      rvRefreshVehicleCount();
      return;""",
        "rv count on clear",
    )
    script = _replace_once(
        script,
        """    count.textContent = total === 0 ? "No results" : (total + (total === 1 ? " result" : " results"));
  }""",
        """    count.textContent = total === 0 ? "No results" : (total + (total === 1 ? " result" : " results"));
    rvRefreshVehicleCount();
  }""",
        "rv count on search",
    )
    script = _replace_once(
        script,
        """  if (collapse) {
    collapse.addEventListener("click", function () {
      document.querySelectorAll(".wiki-item").forEach(function (item) { setOpen(item, false); });
    });
  }
})();
""",
        """  if (collapse) {
    collapse.addEventListener("click", function () {
      document.querySelectorAll(".wiki-item").forEach(function (item) { setOpen(item, false); });
    });
  }
"""
        + RV_VEHICLE_FILTER_JS
        + """})();
""",
        "rv vehicle filters",
    )
    script = _replace_once(
        script,
        """      if (!seen.length) view.classList.remove("has-match");
      else view.classList.add("has-match");""",
        """      if (!seen.length) view.classList.remove("has-match");
      else view.classList.add("has-match");
      if (!seen.length && view.id === "view-vehicles" && (rvAuthorFilter !== "all" || rvSizeFilter !== "all")) {
        var rvFilters = view.querySelector("#rv-vehicle-filters");
        if (rvFilters) {
          rvFilters.classList.remove("wiki-miss");
          var rvHolder = rvFilters.closest(".card");
          if (rvHolder) rvHolder.classList.remove("wiki-miss");
          view.classList.add("has-match");
        }
      }""",
        "rv filters stay reachable",
    )
    return script


def page_js(lang, slug=None):
    if lang not in ("en", "pl"):
        raise SystemExit(f"unknown lang {lang}")
    script = PAGE_JS
    if slug == "rv-interior-rules":
        script = rv_interior_page_js(script)
    if lang == "en":
        return script
    if slug == "rv-interior-rules":
        script = _replace_once(
            script,
            'return rvFoldDims(value.normalize("NFD").replace(/\\p{M}/gu, "").toLowerCase()).replace(/[^\\p{L}\\p{N}\\s]+/gu, "");',
            'return rvFoldDims(value.normalize("NFD").replace(/\\p{M}/gu, "").toLowerCase().replace(/ł/g, "l")).replace(/[^\\p{L}\\p{N}\\s]+/gu, "");',
            "foldText",
        )
        script = _replace_once(
            script,
            "var low = piece.toLowerCase();\n          var u = 0;",
            'var low = piece.toLowerCase();\n          if (low === "ł") low = "l";\n          var u = 0;',
            "foldMap",
        )
        script = _replace_once(
            script,
            'countEl.textContent = shown + " of " + total + " vehicles";',
            'countEl.textContent = shown + " z " + total + " pojazdów";',
            "rv vehicle count",
        )
    else:
        script = _replace_once(
            script,
            'return value.normalize("NFD").replace(/\\p{M}/gu, "").toLowerCase();',
            'return value.normalize("NFD").replace(/\\p{M}/gu, "").toLowerCase().replace(/ł/g, "l");',
            "foldText",
        )
        script = _replace_once(
            script,
            "folded += piece.toLowerCase();",
            'var low = piece.toLowerCase();\n          if (low === "ł") low = "l";\n          folded += low;',
            "foldMap",
        )
    script = _replace_once(
        script,
        """    if (word.length >= 4 && word.slice(-1) === "y" && "aeiou".indexOf(word.charAt(word.length - 2)) === -1) {
      add(word.slice(0, -1) + "ies");
    }
    return list;""",
        """    if (word.length >= 4 && word.slice(-1) === "y" && "aeiou".indexOf(word.charAt(word.length - 2)) === -1) {
      add(word.slice(0, -1) + "ies");
    }
    if (word.length >= 4) {
      var plEnds = ["ami", "ach", "owi", "ow", "om", "em", "ie", "ia", "y", "i", "e", "a", "u"];
      for (var pe = 0; pe < plEnds.length; pe++) {
        var plEnd = plEnds[pe];
        if (word.slice(-plEnd.length) === plEnd) {
          var plStem = word.slice(0, -plEnd.length);
          if (plStem.length >= 3) add(plStem);
        }
      }
    }
    return list;""",
        "stemsOf",
    )
    script = _replace_once(
        script,
        'header.textContent = label + ": " + seen.length + (seen.length === 1 ? " result" : " results");',
        'header.textContent = label + ": " + resultPhrase(seen.length);',
        "group count",
    )
    script = _replace_once(
        script,
        'count.textContent = total === 0 ? "No results" : (total + (total === 1 ? " result" : " results"));',
        'count.textContent = total === 0 ? "Brak wyników" : resultPhrase(total);',
        "total count",
    )
    helper = """  function resultPhrase(n) {
    var n10 = n % 10;
    var n100 = n % 100;
    var word = "wyników";
    if (n === 1) word = "wynik";
    else if (n10 >= 2 && n10 <= 4 && (n100 < 12 || n100 > 14)) word = "wyniki";
    return n + " " + word;
  }
"""
    script = _replace_once(script, "  function foldText(value) {", helper + "  function foldText(value) {", "result helper")
    return script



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


def loosen_lists(text):
    lines = text.splitlines(keepends=True)
    out = []
    in_fence = False
    for line in lines:
        stripped = line.lstrip()
        if stripped.startswith("```"):
            in_fence = not in_fence
        if not in_fence and LIST_RE.match(stripped):
            previous = ""
            for earlier in reversed(out):
                if earlier.strip():
                    previous = earlier.strip()
                    break
            if previous and not LIST_RE.match(previous) and not previous.startswith("|") and not previous.startswith("```"):
                out.append("\n")
        out.append(line)
    return "".join(out)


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


def mark_warnings(scope):
    for para in scope.find_all("p"):
        text = para.get_text(" ", strip=True)
        if (
            text.startswith("Do not")
            or text.startswith("Leave a breed pack enabled")
            or text.startswith("Nie łącz")
            or text.startswith("Zostaw paczkę rasy")
        ):
            classes = list(para.get("class") or [])
            if "warning-banner" not in classes:
                classes.append("warning-banner")
            para["class"] = classes


COLUMN_GUIDES = {
    ("Electrical", "Condition"): (
        ("Electrical", "Your Electrical skill level when the battery is made."),
        ("Condition", "Condition of a new battery at that Electrical level, in percent. At 10 it is always 100%. Below 10 the roll runs from 15 + 7×level to 30 + 7×level, and it is capped at 99%."),
    ),
    ("Input", "Amount", "Notes"): (
        ("Input", "Item the recipe uses."),
        ("Amount", "How much of that item. A bare number is a count. The notes and the amount also say uses, whole containers, or litres (L)."),
        ("Notes", "Extra rule for that row, such as Kept, or which container is the case."),
    ),
    ("Repair", "Kept Tools", "Consumed"): (
        ("Repair", "Which repair this row is."),
        ("Kept Tools", "Tools you still have after the repair. Repairs only raise condition. Charge stays the same."),
        ("Consumed", "Items the repair uses up."),
    ),
    ("Mod", "What you get"): (
        ("Mod", "The mod name."),
        ("What you get", "What that mod adds to the game."),
    ),
    ("Animal", "Names you can meet", "Breeds", "Once it is there"): (
        ("Animal", "One of the eight animals the mod can place. Each animal is equally likely."),
        ("Names you can meet", "Life stages you can find. For that animal, each life stage is equally likely."),
        ("Breeds", "Breeds on that row. Each breed is equally likely after the life stage is chosen."),
        ("Once it is there", "Whether it stays or runs, whether you can pick it up, and whether it needs food, water, and a livestock zone."),
    ),
    ("Setting", "Starts at", "When to change it"): (
        ("Setting", "Sandbox option on the Animal Tracking Overhaul page."),
        ("Starts at", "Value you get if you change nothing. Animal Spawning Range starts at 80 tiles."),
        ("When to change it", "What the slider does. Range is the farthest the animal can sit east, west, north, or south, in tiles, from 40 to 100."),
    ),
    ("Breed", "Where to look"): (
        ("Breed", "Dog breed from the base mod or a breed pack."),
        ("Where to look", "Places that breed can be found."),
    ),
    ("Order", "What it does"): (
        ("Order", "Order you give the dog from the right-click menu."),
        ("What it does", "What the dog does for that order."),
    ),
    ("Skill", "What it changes"): (
        ("Skill", "A dog skill. Each skill runs from 0 to 10."),
        ("What it changes", "What a higher level of that skill changes."),
    ),
    ("Hunting level", "What the dog can do"): (
        ("Hunting level", "The dog's Hunting skill level, from 0 to 10."),
        ("What the dog can do", "What hunting it can do at that level."),
    ),
    ("Trick", "Obedience", "What you do"): (
        ("Trick", "A trick the dog can learn. Tricks use the Obedience level."),
        ("Obedience", "Obedience level the trick needs, from 0 to 10."),
        ("What you do", "How you teach or use that trick."),
    ),
    ("Breed", "Good at", "Weak at", "Bonus while it is with you"): (
        ("Breed", "Dog breed."),
        ("Good at", "What that breed learns or does well."),
        ("Weak at", "What that breed is poor at."),
        ("Bonus while it is with you", "The bonus you get while the dog is close, fed, and loyal. Most breed bonuses also stop if the dog is sick."),
    ),
    ("Bandage", "Wait, at the default settings"): (
        ("Bandage", "Bandage used after you beat a wolf."),
        ("Wait, at the default settings", "How long you wait, at the default sandbox settings, before that wolf can be tamed."),
    ),
    ("Item", "How to get it", "What it is for"): (
        ("Item", "A piece of dog gear."),
        ("How to get it", "Where you find it or how you make it."),
        ("What it is for", "What the dog can do with it."),
    ),
    ("Problem", "What you do"): (
        ("Problem", "An illness, injury, or other problem on the dog."),
        ("What you do", "The remedy or care the page says to use."),
    ),
    ("Item", "What it prevents", "How long"): (
        ("Item", "Something you can give a healthy dog before it is sick."),
        ("What it prevents", "The wounds or illnesses that item protects against."),
        ("How long", "How long that protection lasts. First Aid and Animal Care make protection last longer."),
    ),
    ("Remedy", "You need"): (
        ("Remedy", "A vet recipe everyone starts knowing, unless you turn that off and use the Home Vet magazine."),
        ("You need", "Ingredients and tools the recipe uses."),
    ),
    ("Setting", "Starts", "What to do with it"): (
        ("Setting", "Sandbox option on the Companion Dogs page."),
        ("Starts", "Value at the start if you change nothing."),
        ("What to do with it", "When the page says to move that option."),
    ),
    ("Mod", "Workshop ID", "Mod ID", "Map folder", "Role"): (
        ("Mod", "Workshop mod in this set."),
        ("Workshop ID", "Steam Workshop id, used on the WorkshopItems line."),
        ("Mod ID", "Id used on the Mods line."),
        ("Map folder", "Folder used on the Map line. None means this mod adds no map folder."),
        ("Role", "What that mod does in the set, and which other mod it needs."),
    ),
    ("Source", "Rule"): (
        ("Source", "Which mod the rule comes from: the base mod, an expansion, or the manager."),
        ("Rule", "Which vehicles that mod can give an interior, or what the manager does instead."),
    ),
    ("Rule", "Detail"): (
        ("Rule", "A load-order or install rule."),
        ("Detail", "What goes wrong, or what to put in the server lines, if you ignore it."),
    ),
    ("Step", "Who", "What it does"): (
        ("Step", "One of the two steps that attach a room. Type registration and room association are different."),
        ("Who", "Who does that step: a mod author, an admin, or a player."),
        ("What it does", "What the step changes. Registration makes the vehicle eligible. Association links this vehicle to a free room."),
    ),
    ("Entry", "Exit"): (
        ("Entry", "How you get in, from the base mod. Some vehicles: stand behind the trunk, press V, and choose Enter. Others: sit in a seat first."),
        ("Exit", "How you get out, and the lock note. Right-click the ground. Exit is at the bottom. The trunk can be locked to block entry."),
    ),
    ("Type key", "Example in the file"): (
        ("Type key", "Interior type name in the integration file."),
        ("Example in the file", "An example script name for that type. The script format is Base.ScriptName."),
    ),
    ("Action", "Rule"): (
        ("Action", "A control on the Room Types tab."),
        ("Rule", "When that control can be used, and what it is allowed to change."),
    ),
    ("Action", "When it shows", "Effect"): (
        ("Action", "A right-click action on a vehicle."),
        ("When it shows", "When that action is on the menu."),
        ("Effect", "What it does to the vehicle's room."),
    ),
    ("Button", "Effect"): (
        ("Button", "A button on the Linked Vehicles tab."),
        ("Effect", "What that button does to the selected link."),
    ),
    ("Option", "Default", "Effect"): (
        ("Option", "Sandbox option for RV Interior Manager."),
        ("Default", "Value when you change nothing. 0 on Auto-Dissociate After Idle Days means off."),
        ("Effect", "What the option changes for who may link rooms, and when an idle room is freed."),
    ),
    ("Name", "Mod", "Author", "Room size", "Alone", "Script"): (
        ("Name", "The name the game shows for that script. When a profession copy has no text of its own, the name is the body you see on it, such as Franklin Valuline or Chevalier Step Van. A few entries show the script identifier instead, such as ArmoredMotorhome."),
        ("Mod", "Where the vehicle comes from: Vanilla, the base game, or the mod that adds it, linked to its Steam Workshop page. Both '85 Chevrolet Step-Van and '85 Chevrolet Step-Van Expanded come in one Steam Workshop item, so they share the same link."),
        ("Author", "Who made the vehicle. The Indie Stone makes the vanilla game; for mods, this is the author credited on Steam Workshop or in the mod files, or otherwise the Steam account that published the mod. For ports, both the original authors and the mod's listed authors are kept."),
        ("Room size", "The interior room in tiles, width by length. Sorting goes by area, then by width."),
        ("Alone", "How you get in when playing alone. Sit inside means you get into a seat first. Rear door means you use the back, or a seat."),
        ("Script", "The vehicle script name, as used in the sandbox box and by the admin spawn."),
    ),
    ("What", "At the start", "What you get from it"): (
        ("What", "A part of Wounds Overhaul, or a group of items."),
        ("At the start", "Whether that part is on when you change nothing."),
        ("What you get from it", "What it adds, or what is missing if it is off."),
    ),
    ("First Aid", "Time, when you stand and nothing slows you"): (
        ("First Aid", "Your First Aid level."),
        ("Time, when you stand and nothing slows you", "How long an examination takes at that level when you stand and nothing else slows the bar. At 0 it is about 12 seconds."),
    ),
    ("First Aid", "What is named outright"): (
        ("First Aid", "Your First Aid level."),
        ("What is named outright", "What the examination names at that level. At 0 you only get pain and that something is wrong."),
    ),
    ("Thing", "Where", "How often"): (
        ("Thing", "The item, with the name the game uses."),
        ("Where", "Containers and rooms where it can appear."),
        ("How often", "How often it appears there. Salve is crafting only."),
    ),
    ("Counter", "What you feel, from First Aid 1"): (
        ("Counter", "Blood-loss counter. 100 is about 40% of the blood in the body. The default body has 5 litres. Health loss from blood alone starts at 85, and 100 is the end."),
        ("What you feel, from First Aid 1", "The feeling named at that counter once First Aid is at least 1. Below 1 you only get \"You feel weak and cold\"."),
    ),
    ("Time", "What happens"): (
        ("Time", "How long the tourniquet has been on."),
        ("What happens", "What the limb does after that long. From 4 hours the tissue below starts to die until you loosen it."),
    ),
    ("Blood", "After about", "What you see"): (
        ("Blood", "Sepsis load in the blood. The rows are steps on that scale."),
        ("After about", "About how long an ignored wound takes to reach that step."),
        ("What you see", "The message and the signs at that step."),
    ),
    ("When the swallow", "What you get from it"): (
        ("When the swallow", "When you take the next antibiotic swallow. One dose works for about 16 hours. A full course is 48 hours under the drug, three doses with no gap."),
        ("What you get from it", "Whether that timing is an overdose or moves the course forward."),
    ),
    ("Event", "When the leg breaks", "What else it needs"): (
        ("Event", "The hit that can break a leg, such as a fall that took health or a run-over."),
        ("When the leg breaks", "The roll or the chance of a fracture for that event."),
        ("What else it needs", "The sandbox option that also has to be on, such as Bone Fracture."),
    ),
    ("Landing", "Height", "Impact", "Body part", "Fracture chance, before traits are added"): (
        ("Landing", "How hard the fall was, from no pain up through the harder landings."),
        ("Height", "Fall height in game units. Pain starts at 0.5. Climbing and a ragdoll fall do not use this roll."),
        ("Impact", "Impact speed, as the game calculates it, in metres per second."),
        ("Body part", "Which body parts that landing can roll."),
        ("Fracture chance, before traits are added", "Chance of a fracture from that landing before traits change it."),
    ),
    ("What you add", "Effect"): (
        ("What you add", "Extra load or another condition on the fall."),
        ("Effect", "How that changes fall damage or the fracture chance."),
    ),
    ("What you do", "Effect"): (
        ("What you do", "What you do with the open fracture, such as walking or fitting a splint."),
        ("Effect", "How the wound changes. A splint is not treatment of the bone."),
    ),
    ("Needle", "Quality ceiling", "With a needle holder"): (
        ("Needle", "The needle. The mod takes the best needle from the bag. The ceiling is the tool, not the skill."),
        ("Quality ceiling", "Best stitch quality that needle can reach, in percent."),
        ("With a needle holder", "That ceiling when you also use a needle holder. The holder adds 10% and will not go past 100%."),
    ),
    ("Quality", "How long it holds continuous running, at First Aid below 3"): (
        ("Quality", "Stitch quality, in percent."),
        ("How long it holds continuous running, at First Aid below 3", "How long that stitch holds continuous running when First Aid is below 3. Walking does not tear it. From First Aid 7 the same 50% stitch holds about three hours instead of one."),
    ),
    ("Where", "How often it sits by a joint and has to come out"): (
        ("Where", "The body part the glass or bullet is in."),
        ("How often it sits by a joint and has to come out", "How often it sits by a joint and has to come out before you stitch."),
    ),
    ("Degree", "What it is", "Treatment"): (
        ("Degree", "Burn degree, from how large a burn the game gave and how long you are still burning."),
        ("What it is", "What that degree looks like."),
        ("Treatment", "How it is treated, and about how long that takes."),
    ),
    ("", "Cream", "Herbal salve"): (
        ("What is compared", "The row: how long it holds, infection, pain, or uses in the tube. The table leaves this header blank."),
        ("Cream", "Burn cream, the one already in the world."),
        ("Herbal salve", "Herbal burn salve, which you have to make."),
    ),
    ("From the clamp", "What happens"): (
        ("From the clamp", "Time since a deep burn clamped shut around an arm or a leg."),
        ("What happens", "What the limb does. After six hours the limb does not come back."),
    ),
    ("Way", "Effect"): (
        ("Way", "How you warm thawed frostbite. Boiling water is too hot."),
        ("Effect", "Whether that water helps. Water about body warmth is the right way."),
    ),
    ("Degree, the text in the game", "After thawing"): (
        ("Degree, the text in the game", "The frostbite line the game shows."),
        ("After thawing", "What that degree does after it thaws, and about how long it takes."),
    ),
    ("Drug", "One dose", "Safe", "Already poison", "How long it works"): (
        ("Drug", "The drug."),
        ("One dose", "The dose size on the mod's scale, and the poison threshold."),
        ("Safe", "How many you can take without crossing the threshold."),
        ("Already poison", "What counts as poisoning."),
        ("How long it works", "About how long one dose works."),
    ),
    ("Setting", "Start", "When to move it"): (
        ("Setting", "Sandbox option on the Wounds Overhaul page. The world host sets it for everyone."),
        ("Start", "Value at the start if you change nothing."),
        ("When to move it", "When the page says to move that slider, and what the change does."),
    ),
}

COLUMN_GUIDES_PL = {
    ("Electrical", "Condition"): (
        ("Electrical", "Twój poziom umiejętności Electrical w chwili wytworzenia akumulatora."),
        ("Condition", "Stan nowego akumulatora przy tym poziomie Electrical, w procentach. Przy 10 zawsze jest 100%. Poniżej 10 los idzie od 15 + 7×poziom do 30 + 7×poziom i nie przekracza 99%."),
    ),
    ("Input", "Amount", "Notes"): (
        ("Input", "Przedmiot, którego używa przepis."),
        ("Amount", "Ile tego przedmiotu. Sama liczba to sztuki. Notatki i ilość mówią też o użyciach, całych pojemnikach albo litrach (L)."),
        ("Notes", "Dodatkowa zasada dla tego wiersza, na przykład Kept, albo który pojemnik jest opakowaniem."),
    ),
    ("Repair", "Kept Tools", "Consumed"): (
        ("Repair", "Która to naprawa."),
        ("Kept Tools", "Narzędzia, które zostają po naprawie. Naprawy podnoszą tylko stan. Poziom naładowania zostaje bez zmian."),
        ("Consumed", "Przedmioty, które naprawa zużywa."),
    ),
    ("Mod", "What you get"): (
        ("Mod", "Nazwa moda."),
        ("What you get", "Co ten mod dodaje do gry."),
    ),
    ("Animal", "Names you can meet", "Breeds", "Once it is there"): (
        ("Animal", "Jedno z ośmiu zwierząt, które mod może umieścić. Każde zwierzę jest tak samo prawdopodobne."),
        ("Names you can meet", "Etapy życia, które możesz spotkać. U danego zwierzęcia każdy etap życia jest tak samo prawdopodobny."),
        ("Breeds", "Rasy w tym wierszu. Każda rasa jest tak samo prawdopodobna po wybraniu etapu życia."),
        ("Once it is there", "Czy zostaje, czy ucieka, czy możesz je podnieść i czy potrzebuje jedzenia, wody i strefy dla zwierząt."),
    ),
    ("Setting", "Starts at", "When to change it"): (
        ("Setting", "Opcja sandboxa na stronie Animal Tracking Overhaul."),
        ("Starts at", "Wartość, gdy nic nie zmieniasz. Animal Spawning Range startuje od 80 kratek."),
        ("When to change it", "Co robi suwak. Range to najdalsze miejsce, w którym zwierzę może stanąć na wschód, zachód, północ albo południe, w kratkach, od 40 do 100."),
    ),
    ("Breed", "Where to look"): (
        ("Breed", "Rasa psa z podstawowego moda albo z paczki ras."),
        ("Where to look", "Miejsca, w których tę rasę można znaleźć."),
    ),
    ("Order", "What it does"): (
        ("Order", "Polecenie, które dajesz psu z menu prawego przycisku."),
        ("What it does", "Co pies robi przy tym poleceniu."),
    ),
    ("Skill", "What it changes"): (
        ("Skill", "Umiejętność psa. Każda idzie od 0 do 10."),
        ("What it changes", "Co zmienia wyższy poziom tej umiejętności."),
    ),
    ("Hunting level", "What the dog can do"): (
        ("Hunting level", "Poziom umiejętności Hunting psa, od 0 do 10."),
        ("What the dog can do", "Co pies potrafi upolować na tym poziomie."),
    ),
    ("Trick", "Obedience", "What you do"): (
        ("Trick", "Sztuczka, której pies może się nauczyć. Sztuczki używają poziomu Obedience."),
        ("Obedience", "Poziom Obedience, którego sztuczka wymaga, od 0 do 10."),
        ("What you do", "Jak uczysz tej sztuczki albo jak jej używasz."),
    ),
    ("Breed", "Good at", "Weak at", "Bonus while it is with you"): (
        ("Breed", "Rasa psa."),
        ("Good at", "W czym ta rasa jest dobra albo czego uczy się dobrze."),
        ("Weak at", "W czym ta rasa jest słaba."),
        ("Bonus while it is with you", "Premia, którą masz, gdy pies jest blisko, nakarmiony i lojalny. Większość premii rasowych znika też, gdy pies jest chory."),
    ),
    ("Bandage", "Wait, at the default settings"): (
        ("Bandage", "Bandaż użyty po tym, jak pokonasz wilka."),
        ("Wait, at the default settings", "Jak długo czekasz, przy domyślnych ustawieniach sandboxa, zanim tego wilka da się oswoić."),
    ),
    ("Item", "How to get it", "What it is for"): (
        ("Item", "Element ekwipunku psa."),
        ("How to get it", "Gdzie go znajdziesz albo jak go zrobisz."),
        ("What it is for", "Co pies może z nim zrobić."),
    ),
    ("Problem", "What you do"): (
        ("Problem", "Choroba, uraz albo inny problem psa."),
        ("What you do", "Środek albo opieka, którą strona każe zastosować."),
    ),
    ("Item", "What it prevents", "How long"): (
        ("Item", "Coś, co możesz dać zdrowemu psu, zanim zachoruje."),
        ("What it prevents", "Rany albo choroby, przed którymi ten przedmiot chroni."),
        ("How long", "Jak długo ta ochrona trwa. First Aid i Animal Care wydłużają ochronę."),
    ),
    ("Remedy", "You need"): (
        ("Remedy", "Przepis weterynaryjny, który każdy zna od startu, chyba że to wyłączysz i użyjesz magazynu Home Vet."),
        ("You need", "Składniki i narzędzia, których przepis używa."),
    ),
    ("Setting", "Starts", "What to do with it"): (
        ("Setting", "Opcja sandboxa na stronie Companion Dogs."),
        ("Starts", "Wartość na starcie, gdy nic nie zmieniasz."),
        ("What to do with it", "Kiedy strona każe ruszyć tę opcję."),
    ),
    ("Mod", "Workshop ID", "Mod ID", "Map folder", "Role"): (
        ("Mod", "Mod z Workshopu w tym zestawie."),
        ("Workshop ID", "Id Steam Workshop, używane w linii WorkshopItems."),
        ("Mod ID", "Id używane w linii Mods."),
        ("Map folder", "Folder używany w linii Map. None znaczy, że ten mod nie dodaje folderu mapy."),
        ("Role", "Co ten mod robi w zestawie i jakiego innego moda potrzebuje."),
    ),
    ("Source", "Rule"): (
        ("Source", "Z którego moda jest zasada: podstawowy mod, rozszerzenie albo manager."),
        ("Rule", "Jakim pojazdom ten mod może dać wnętrze, albo co zamiast tego robi manager."),
    ),
    ("Rule", "Detail"): (
        ("Rule", "Zasada kolejności ładowania albo instalacji."),
        ("Detail", "Co się psuje albo co wpisać w linie serwera, jeśli ją pominiesz."),
    ),
    ("Step", "Who", "What it does"): (
        ("Step", "Jeden z dwóch kroków, które przypinają pomieszczenie. Rejestracja typu i powiązanie pomieszczenia to różne rzeczy."),
        ("Who", "Kto wykonuje ten krok: autor moda, admin albo gracz."),
        ("What it does", "Co krok zmienia. Rejestracja sprawia, że pojazd może dostać wnętrze. Powiązanie łączy ten pojazd z wolnym pomieszczeniem."),
    ),
    ("Entry", "Exit"): (
        ("Entry", "Jak wejść, według podstawowego moda. Część pojazdów: stań za bagażnikiem, naciśnij V i wybierz Enter. Inne: najpierw usiądź na siedzeniu."),
        ("Exit", "Jak wyjść i uwaga o zamku. Kliknij prawym przyciskiem w ziemię. Wyjście jest na dole. Bagażnik można zamknąć, żeby zablokować wejście."),
    ),
    ("Type key", "Example in the file"): (
        ("Type key", "Nazwa typu wnętrza w pliku integracji."),
        ("Example in the file", "Przykładowa nazwa skryptu dla tego typu. Format skryptu to Base.ScriptName."),
    ),
    ("Action", "Rule"): (
        ("Action", "Kontrolka na zakładce Room Types."),
        ("Rule", "Kiedy tej kontrolki można użyć i co wolno nią zmienić."),
    ),
    ("Action", "When it shows", "Effect"): (
        ("Action", "Akcja z prawego przycisku na pojeździe."),
        ("When it shows", "Kiedy ta akcja jest w menu."),
        ("Effect", "Co robi z pomieszczeniem pojazdu."),
    ),
    ("Button", "Effect"): (
        ("Button", "Przycisk na zakładce Linked Vehicles."),
        ("Effect", "Co ten przycisk robi z wybranym powiązaniem."),
    ),
    ("Option", "Default", "Effect"): (
        ("Option", "Opcja sandboxa dla RV Interior Manager."),
        ("Default", "Wartość, gdy nic nie zmieniasz. 0 przy Auto-Dissociate After Idle Days oznacza wyłączenie."),
        ("Effect", "Co opcja zmienia: kto może wiązać pomieszczenia i kiedy bezczynne pomieszczenie jest zwalniane."),
    ),
    ("Nazwa", "Mod", "Autor", "Rozmiar pomieszczenia", "Gra solo", "Skrypt"): (
        ("Nazwa", "Nazwa, którą gra wyświetla dla danego skryptu. Gdy wersja pojazdu przypisana do zawodu nie ma własnego tekstu, nazwą jest karoseria, którą widać, na przykład Franklin Valuline lub Chevalier Step Van. Kilka pozycji pokazuje zamiast tego identyfikator skryptu, na przykład ArmoredMotorhome."),
        ("Mod", "Skąd pochodzi pojazd: Vanilla, czyli podstawowa gra, albo mod, który go dodaje, z linkiem do jego strony w Steam Workshop. '85 Chevrolet Step-Van i '85 Chevrolet Step-Van Expanded są w jednym pakiecie Steam Workshop, więc mają ten sam link."),
        ("Autor", "Kto stworzył pojazd. The Indie Stone tworzy podstawową grę. W przypadku modów podano autorów wymienionych na Steam Workshop lub w plikach moda, a jeśli ich nie ma, konto Steam, które opublikowało mod. Przy portach zachowano zarówno pierwotnych autorów, jak i autorów wymienionych w modzie."),
        ("Rozmiar pomieszczenia", "Wymiary wnętrza w polach, szerokość na długość. Sortowanie według powierzchni, a potem szerokości."),
        ("Gra solo", "Jak wejść do środka, grając samemu. Usiądź w środku oznacza, że najpierw zajmujesz miejsce w pojeździe. Tylne drzwi oznaczają, że wchodzisz od tyłu albo zajmujesz miejsce w pojeździe."),
        ("Skrypt", "Nazwa skryptu pojazdu, używana w polu piaskownicy i do tworzenia pojazdu przez admina."),
    ),
    ("Co", "Na starcie", "Co z tego masz"): (
        ("Co", "Część Wounds Overhaul albo grupa przedmiotów."),
        ("Na starcie", "Czy ta część jest włączona, gdy nic nie zmieniasz."),
        ("Co z tego masz", "Co dodaje, albo czego brakuje, gdy jest wyłączona."),
    ),
    ("Pierwsza Pomoc", "Czas, gdy stoisz i nic cię nie spowalnia"): (
        ("Pierwsza Pomoc", "Twój poziom Pierwszej Pomocy."),
        ("Czas, gdy stoisz i nic cię nie spowalnia", "Jak długo trwa badanie na tym poziomie, gdy stoisz i nic innego nie spowalnia paska. Przy 0 to około 12 sekund."),
    ),
    ("Pierwsza Pomoc", "Co jest nazwane wprost"): (
        ("Pierwsza Pomoc", "Twój poziom Pierwszej Pomocy."),
        ("Co jest nazwane wprost", "Co badanie nazywa wprost na tym poziomie. Przy 0 dostajesz tylko ból i to, że coś jest nie tak."),
    ),
    ("Rzecz", "Gdzie", "Jak często"): (
        ("Rzecz", "Przedmiot, z nazwą, której używa gra."),
        ("Gdzie", "Pojemniki i pomieszczenia, w których może się pojawić."),
        ("Jak często", "Jak często się tam pojawia. Maść jest tylko z wytwarzania."),
    ),
    ("Licznik", "Co czujesz, od Pierwszej Pomocy 1"): (
        ("Licznik", "Licznik utraty krwi. 100 to około 40% krwi w ciele. Domyślne ciało ma 5 litrów. Utrata zdrowia od samej krwi zaczyna się przy 85, a 100 to koniec."),
        ("Co czujesz, od Pierwszej Pomocy 1", "Odczucie nazwane przy tym liczniku, gdy Pierwsza Pomoc jest co najmniej 1. Poniżej 1 dostajesz tylko \"You feel weak and cold\"."),
    ),
    ("Czas", "Co się dzieje"): (
        ("Czas", "Jak długo opaska uciskowa jest założona."),
        ("Co się dzieje", "Co kończyna robi po tym czasie. Od 4 godzin tkanka poniżej zaczyna obumierać, dopóki jej nie poluzujesz."),
    ),
    ("Krew", "Po około", "Co widzisz"): (
        ("Krew", "Ładunek sepsy we krwi. Wiersze to stopnie na tej skali."),
        ("Po około", "Mniej więcej ile czasu zajmuje zignorowanej ranie dojście do tego stopnia."),
        ("Co widzisz", "Komunikat i objawy na tym stopniu."),
    ),
    ("Kiedy łyk", "Co z tego"): (
        ("Kiedy łyk", "Kiedy bierzesz następny łyk antybiotyku. Jedna dawka działa około 16 godzin. Pełna kuracja to 48 godzin pod lekiem, trzy dawki bez przerwy."),
        ("Co z tego", "Czy ten czas to przedawkowanie, czy kuracja idzie dalej."),
    ),
    ("Zdarzenie", "Kiedy pęka noga", "Czego jeszcze trzeba"): (
        ("Zdarzenie", "Uderzenie, które może złamać nogę, na przykład upadek, który zabrał zdrowie, albo potrącenie."),
        ("Kiedy pęka noga", "Los albo szansa złamania przy tym zdarzeniu."),
        ("Czego jeszcze trzeba", "Opcja sandboxa, która też musi być włączona, na przykład Bone Fracture."),
    ),
    ("Lądowanie", "Wysokość", "Uderzenie", "Część ciała", "Szansa złamania, zanim dojdą cechy"): (
        ("Lądowanie", "Jak twarde było lądowanie, od braku bólu aż po twardsze lądowania."),
        ("Wysokość", "Wysokość upadku w jednostkach gry. Ból zaczyna się przy 0,5. Wspinaczka i upadek ragdoll nie używają tego losu."),
        ("Uderzenie", "Prędkość uderzenia, tak jak liczy ją gra, w metrach na sekundę."),
        ("Część ciała", "Które części ciała to lądowanie może wylosować."),
        ("Szansa złamania, zanim dojdą cechy", "Szansa złamania z tego lądowania, zanim zmienią ją cechy."),
    ),
    ("Co dokładasz", "Skutek"): (
        ("Co dokładasz", "Dodatkowy ciężar albo inny warunek przy upadku."),
        ("Skutek", "Jak to zmienia obrażenia od upadku albo szansę złamania."),
    ),
    ("Co robisz", "Skutek"): (
        ("Co robisz", "Co robisz z otwartym złamaniem, na przykład chodzisz albo zakładasz szynę."),
        ("Skutek", "Jak zmienia się rana. Szyna nie jest leczeniem kości."),
    ),
    ("Igła", "Sufit jakości", "Z imadłem do igieł"): (
        ("Igła", "Igła. Mod bierze najlepszą igłę z torby. Sufit to narzędzie, nie umiejętność."),
        ("Sufit jakości", "Najlepsza jakość szwu, do jakiej ta igła może dojść, w procentach."),
        ("Z imadłem do igieł", "Ten sufit, gdy używasz też imadła do igieł. Imadło dodaje 10% i nie przekroczy 100%."),
    ),
    ("Jakość", "Jak długo trzyma ciągły bieg, przy Pierwszej Pomocy poniżej 3"): (
        ("Jakość", "Jakość szwu, w procentach."),
        ("Jak długo trzyma ciągły bieg, przy Pierwszej Pomocy poniżej 3", "Jak długo ten szew trzyma ciągły bieg, gdy Pierwsza Pomoc jest poniżej 3. Chód go nie zrywa. Od Pierwszej Pomocy 7 ten sam szew 50% trzyma około trzech godzin zamiast jednej."),
    ),
    ("Gdzie", "Jak często siedzi przy stawie i trzeba ją wyjąć"): (
        ("Gdzie", "Część ciała, w której jest szkło albo kula."),
        ("Jak często siedzi przy stawie i trzeba ją wyjąć", "Jak często siedzi przy stawie i trzeba ją wyjąć, zanim szyjesz."),
    ),
    ("Stopień", "Co to jest", "Leczenie"): (
        ("Stopień", "Stopień oparzenia, od tego, jak duże oparzenie dała gra i jak długo jeszcze się palisz."),
        ("Co to jest", "Jak ten stopień wygląda."),
        ("Leczenie", "Jak się je leczy i mniej więcej ile to trwa."),
    ),
    ("", "Krem", "Maść ziołowa"): (
        ("Co jest porównywane", "Wiersz: jak długo trzyma, zakażenie, ból albo użycia w tubce. Tabela zostawia ten nagłówek pusty."),
        ("Krem", "Krem na oparzenia, ten, który już jest w świecie."),
        ("Maść ziołowa", "Ziołowa maść na oparzenia, którą trzeba zrobić."),
    ),
    ("Od zacisku", "Co się dzieje"): (
        ("Od zacisku", "Czas od chwili, gdy głębokie oparzenie zacisnęło się wokół ręki albo nogi."),
        ("Co się dzieje", "Co robi kończyna. Po sześciu godzinach kończyna nie wraca."),
    ),
    ("Sposób", "Skutek"): (
        ("Sposób", "Jak ogrzewasz rozmrożone odmrożenie. Wrzątek jest za gorący."),
        ("Skutek", "Czy ta woda pomaga. Woda mniej więcej o cieple ciała jest właściwym sposobem."),
    ),
    ("Stopień, napis w grze", "Po rozmrożeniu"): (
        ("Stopień, napis w grze", "Linia odmrożenia, którą pokazuje gra."),
        ("Po rozmrożeniu", "Co ten stopień robi po rozmrożeniu i mniej więcej ile to trwa."),
    ),
    ("Lek", "Jedna dawka", "Bezpiecznie", "Już trucizna", "Jak długo działa"): (
        ("Lek", "Lek."),
        ("Jedna dawka", "Wielkość dawki na skali moda i próg trucizny."),
        ("Bezpiecznie", "Ile możesz wziąć, nie przekraczając progu."),
        ("Już trucizna", "Co liczy się jako zatrucie."),
        ("Jak długo działa", "Mniej więcej jak długo działa jedna dawka."),
    ),
    ("Ustawienie", "Start", "Kiedy ruszyć"): (
        ("Ustawienie", "Opcja sandboxa na stronie Wounds Overhaul. Gospodarz świata ustawia ją dla wszystkich."),
        ("Start", "Wartość na starcie, gdy nic nie zmieniasz."),
        ("Kiedy ruszyć", "Kiedy strona każe ruszyć ten suwak i co zmiana robi."),
    ),
}


def column_explained(table):
    node = table.previous_sibling
    while isinstance(node, NavigableString) and not str(node).strip():
        node = node.previous_sibling
    if getattr(node, "name", None) != "p":
        return None
    text = node.get_text(" ", strip=True)
    if not re.search(r"\bcolumns?\b", text, re.I):
        return None
    headers = [th.get_text(" ", strip=True) for th in table.find_all("th")]
    headers = [header for header in headers if header]
    if len(headers) < 2:
        return None
    low = text.lower()
    if not all(header.lower() in low for header in headers):
        return None
    return node


def column_guide(soup, table, note, lang):
    headers = [th.get_text(" ", strip=True) for th in table.find_all("th")]
    text = note.get_text(" ", strip=True)
    guide = soup.new_tag("div")
    guide["class"] = ["column-guide"]
    title = soup.new_tag("h3")
    title.string = "Column guide" if lang == "en" else "Objaśnienie kolumn"
    guide.append(title)
    dl = soup.new_tag("dl")
    explained = 0
    for header in headers:
        if not header:
            continue
        match = re.search(re.escape(header) + r"\s*(?:[:=]| is | means )\s*([^.;]+)", text, re.I)
        if not match:
            continue
        detail = match.group(1).strip(" ,")
        if not detail or detail.lower() == header.lower():
            continue
        dt = soup.new_tag("dt")
        dt.string = header
        dd = soup.new_tag("dd")
        dd.string = detail
        dl.append(dt)
        dl.append(dd)
        explained += 1
    if explained == 0:
        return None
    guide.append(dl)
    return guide


def header_labels(table):
    header_row = None
    thead = table.find("thead")
    if thead:
        rows = thead.find_all("tr")
        if rows:
            header_row = rows[-1]
    if header_row is None:
        first = table.find("tr")
        if first and first.find("th"):
            header_row = first
    if header_row is None:
        return []
    labels = []
    for cell in header_row.find_all(["th", "td"], recursive=False):
        text = cell.get_text(" ", strip=True)
        span = int(cell.get("colspan") or 1)
        labels.extend([text] * max(1, span))
    return labels


def label_body_cells(table):
    labels = header_labels(table)
    if not labels:
        return
    for row in table.find_all("tr"):
        if row.find("th"):
            continue
        index = 0
        for cell in row.find_all("td", recursive=False):
            if index < len(labels) and labels[index] and not cell.get("data-label"):
                cell["data-label"] = labels[index]
            span = int(cell.get("colspan") or 1)
            index += max(1, span)


def mapped_guide(soup, table, lang):
    labels = header_labels(table)
    guides = COLUMN_GUIDES if lang == "en" else COLUMN_GUIDES_PL
    spec = guides.get(tuple(labels))
    if spec is None:
        return None
    if len(spec) != len(labels):
        raise SystemExit(f"column guide length mismatch for {labels}")
    header_row = None
    thead = table.find("thead")
    if thead and thead.find("tr"):
        header_row = thead.find_all("tr")[-1]
    else:
        header_row = table.find("tr")
    cells = []
    for cell in header_row.find_all(["th", "td"], recursive=False):
        span = max(1, int(cell.get("colspan") or 1))
        cells.extend([cell] * span)
    if len(cells) != len(spec):
        raise SystemExit(f"column guide cells mismatch for {labels}")
    for cell, (name, detail) in zip(cells, spec):
        cell["title"] = detail
    guide = soup.new_tag("div")
    guide["class"] = ["column-guide"]
    title = soup.new_tag("h3")
    title.string = "Column guide" if lang == "en" else "Objaśnienie kolumn"
    guide.append(title)
    dl = soup.new_tag("dl")
    for name, detail in spec:
        dt = soup.new_tag("dt")
        dt.string = name
        dd = soup.new_tag("dd")
        dd.string = detail
        dl.append(dt)
        dl.append(dd)
    guide.append(dl)
    return guide


RV_PL_HEADERS = {
    "Mod": "Mod",
    "Workshop ID": "ID w Workshop",
    "Mod ID": "ID moda",
    "Map folder": "Folder mapy",
    "Role": "Rola",
    "Source": "Źródło",
    "Rule": "Zasada",
    "Detail": "Szczegóły",
    "Step": "Krok",
    "Who": "Kto",
    "What it does": "Co się dzieje",
    "Entry": "Wejście",
    "Exit": "Wyjście",
    "Type key": "Klucz typu",
    "Example in the file": "Przykład w pliku",
    "Action": "Akcja",
    "When it shows": "Kiedy się pojawia",
    "Effect": "Efekt",
    "Button": "Przycisk",
    "Option": "Opcja",
    "Default": "Wartość domyślna",
}

RV_PL_NONE_GUIDE = "Folder używany w linii Map. None znaczy, że ten mod nie dodaje folderu mapy."
RV_PL_BRAK_GUIDE = "Folder używany w linii Map. Brak znaczy, że ten mod nie dodaje folderu mapy."


def translate_rv_pl_table_headers(root):
    for table_index, table in enumerate(root.find_all("table")):
        for th in table.find_all("th"):
            for child in list(th.children):
                if not isinstance(child, NavigableString):
                    continue
                raw = str(child)
                key = raw.strip()
                if key in RV_PL_HEADERS:
                    child.replace_with(raw.replace(key, RV_PL_HEADERS[key], 1))
            if th.get("title") == RV_PL_NONE_GUIDE:
                th["title"] = RV_PL_BRAK_GUIDE
        for cell in table.find_all("td"):
            label = cell.get("data-label")
            if label in RV_PL_HEADERS:
                cell["data-label"] = RV_PL_HEADERS[label]
            if table_index == 0 and cell.find(True) is None and cell.get_text(strip=True) == "none":
                for child in list(cell.children):
                    if isinstance(child, NavigableString) and str(child).strip() == "none":
                        child.replace_with(str(child).replace("none", "brak", 1))
        wrap = table.find_parent("div", class_="table-wrap")
        guide = wrap.find_next_sibling("div", class_="column-guide") if wrap is not None else None
        if guide is None:
            continue
        for dt in guide.find_all("dt"):
            key = dt.get_text(strip=True)
            if key in RV_PL_HEADERS and dt.string is not None:
                dt.string.replace_with(RV_PL_HEADERS[key])
        for dd in guide.find_all("dd"):
            if dd.get_text(strip=True) == RV_PL_NONE_GUIDE and dd.string is not None:
                dd.string.replace_with(RV_PL_BRAK_GUIDE)


def rv_pl_source_without_translated_headers(source_text):
    kept = []
    for line in source_text.splitlines():
        stripped = line.strip()
        if stripped.startswith("|"):
            cells = [cell.strip().strip("`") for cell in stripped.strip("|").split("|")]
            if cells and all(not cell or cell in RV_PL_HEADERS for cell in cells):
                continue
        kept.append(line)
    return "\n".join(kept)


def enhance_tables(root, soup, lang):
    tables = root.find_all("table")
    filter_label = "Filter table" if lang == "en" else "Filtruj tabelę"
    filter_placeholder = "Filter this table" if lang == "en" else "Filtruj tę tabelę"
    for index, table in enumerate(tables, 1):
        label_body_cells(table)
        note = column_explained(table)
        for th in table.find_all("th"):
            classes = list(th.get("class") or [])
            if "sortable" not in classes:
                classes.append("sortable")
            th["class"] = classes
            if th.find("span", class_="sort-arrow") is None:
                arrow = soup.new_tag("span")
                arrow["class"] = ["sort-arrow"]
                arrow["aria-hidden"] = "true"
                th.append(arrow)
        body = table.find("tbody")
        rows = body.find_all("tr", recursive=False) if body else []
        guide = mapped_guide(soup, table, lang)
        if guide is None and note is not None:
            guide = column_guide(soup, table, note, lang)
        if guide is None:
            raise SystemExit("no column guide for " + " | ".join(header_labels(table)))
        wrap = soup.new_tag("div")
        wrap["class"] = ["table-wrap"]
        table.wrap(wrap)
        if len(rows) > 8 and table.get("id") != "rv-vehicles":
            bar = soup.new_tag("div")
            bar["class"] = ["controls-bar"]
            field_id = f"table-filter-{index}"
            label = soup.new_tag("label")
            label["for"] = field_id
            label["class"] = ["table-filter-label"]
            label.string = filter_label
            field = soup.new_tag("input")
            field["id"] = field_id
            field["class"] = ["input", "search-input", "table-filter"]
            field["type"] = "search"
            field["placeholder"] = filter_placeholder
            bar.append(label)
            bar.append(field)
            wrap.insert_before(bar)
        if guide is not None:
            wrap.insert_after(guide)


def ensure_heading_ids(headings, used):
    for heading in headings:
        current = heading.get("id") or ""
        if current and current not in used:
            used.add(current)
            continue
        base = slugify(heading.get_text(" ", strip=True)) or "section"
        heading["id"] = unique_id(base, used)


def preamble_is_long(nodes):
    text_len = 0
    has_table = False
    for node in nodes:
        if not getattr(node, "name", None):
            text_len += len(str(node).strip())
            continue
        if node.name == "table" or node.select_one("table"):
            has_table = True
        text_len += len(node.get_text(" ", strip=True))
    return has_table or text_len > 480


def wrap_recipes(soup, nodes):
    out = []
    index = 0
    while index < len(nodes):
        node = nodes[index]
        if getattr(node, "name", None) == "h3":
            item = soup.new_tag("div")
            item["class"] = ["wiki-item"]
            button = soup.new_tag("button")
            button["type"] = "button"
            button["class"] = ["wiki-head"]
            button["aria-expanded"] = "false"
            label = soup.new_tag("span")
            label.append(node)
            chev = soup.new_tag("span")
            chev["class"] = ["wiki-chev"]
            chev["aria-hidden"] = "true"
            chev.string = "\u25b8"
            button.append(label)
            button.append(chev)
            body = soup.new_tag("div")
            body["class"] = ["wiki-body"]
            index += 1
            while index < len(nodes) and getattr(nodes[index], "name", None) != "h3":
                body.append(nodes[index])
                index += 1
            item.append(button)
            item.append(body)
            out.append(item)
        else:
            out.append(node)
            index += 1
    return out


def take_nodes(root):
    nodes = []
    for child in list(root.contents):
        if isinstance(child, NavigableString) and not str(child).strip():
            continue
        nodes.append(child.extract())
    preamble = []
    sections = []
    current = None
    for node in nodes:
        if getattr(node, "name", None) == "h2":
            current = {"heading": node, "rest": []}
            sections.append(current)
        elif current is None:
            preamble.append(node)
        else:
            current["rest"].append(node)
    return preamble, sections


def heading_text(section):
    return section["heading"].get_text(" ", strip=True)


def norm_heading(text):
    return " ".join(text.split()).casefold()


def group_aliases(entry):
    if isinstance(entry, str):
        return [entry]
    return [str(name) for name in entry]


def fail_group_match(slug, message, expected, actual):
    exp = "\n".join(expected)
    act = "\n".join(actual)
    raise SystemExit(f"{slug}: {message}\nexpected:\n{exp}\nactual:\n{act}")


def assign_sections(slug, sections, groups, mode):
    if len(groups) > 5:
        raise SystemExit(f"{slug}: tab config has {len(groups)} groups; the maximum is 5")
    titles = [heading_text(section) for section in sections]
    if mode == "exact":
        expected = []
        for group in groups:
            if not group["sections"]:
                raise SystemExit(f"{slug}: group {group['label']!r} has no sections")
            for entry in group["sections"]:
                if not isinstance(entry, str):
                    raise SystemExit(f"{slug}: exact tab groups need heading strings")
                expected.append(entry)
        if titles != expected:
            fail_group_match(slug, "h2 list does not match the tab config", expected, titles)
        assigned = []
        cursor = 0
        for group in groups:
            count = len(group["sections"])
            chunk = sections[cursor:cursor + count]
            cursor += count
            assigned.append((group["label"], chunk))
        return assigned
    if mode != "alias":
        raise SystemExit(f"{slug}: unknown group_match {mode!r}")
    slots = []
    for group_index, group in enumerate(groups):
        if not group["sections"]:
            raise SystemExit(f"{slug}: group {group['label']!r} has no sections")
        for entry in group["sections"]:
            names = group_aliases(entry)
            if not names or any(not name.strip() for name in names):
                raise SystemExit(f"{slug}: empty heading alias in {group['label']!r}")
            slots.append({
                "group": group_index,
                "aliases": [norm_heading(name) for name in names],
                "primary": names[0],
                "section": None,
            })
    alias_map = {}
    for slot_index, slot in enumerate(slots):
        for alias in slot["aliases"]:
            if alias in alias_map:
                raise SystemExit(f"{slug}: duplicate heading alias {alias!r}")
            alias_map[alias] = slot_index
    unmatched = []
    for section in sections:
        slot_index = alias_map.get(norm_heading(heading_text(section)))
        if slot_index is None:
            unmatched.append(heading_text(section))
            continue
        slot = slots[slot_index]
        if slot["section"] is not None:
            raise SystemExit(f"{slug}: repeated heading {heading_text(section)!r}")
        slot["section"] = section
    if unmatched:
        fail_group_match(
            slug,
            "h2 matches no group",
            [slot["primary"] for slot in slots],
            unmatched,
        )
    open_slots = [slot for slot in slots if slot["section"] is None]
    if open_slots:
        missing = [slot["primary"] for slot in open_slots]
        fail_group_match(
            slug,
            "h2 list does not match the tab config",
            missing,
            titles,
        )
    order = {id(section): index for index, section in enumerate(sections)}
    buckets = [[] for _ in groups]
    for slot in slots:
        buckets[slot["group"]].append(slot["section"])
    assigned = []
    for group, chunk in zip(groups, buckets):
        chunk.sort(key=lambda section: order[id(section)])
        if not chunk:
            raise SystemExit(f"{slug}: group {group['label']!r} is empty")
        assigned.append((group["label"], chunk))
    return assigned


def mark_card_title(heading):
    classes = list(heading.get("class") or [])
    if "card-title" not in classes:
        classes.append("card-title")
    heading["class"] = classes


def make_card(soup, heading, lead, rest):
    card = soup.new_tag("div")
    card["class"] = ["card"]
    for node in lead:
        card.append(node)
    header = soup.new_tag("div")
    header["class"] = ["card-header"]
    holder = soup.new_tag("div")
    holder.append(heading)
    header.append(holder)
    card.append(header)
    for node in rest:
        card.append(node)
    return card


def build_views(soup, preamble, sections, page, lang):
    collapsible = page["collapsible"]
    used = set()
    long = bool(preamble) and preamble_is_long(preamble)
    if long or not sections:
        used.add("overview")
    headings = []
    for sec in sections:
        headings.append(sec["heading"])
        for node in sec["rest"]:
            if getattr(node, "name", None) == "h3":
                headings.append(node)
    ensure_heading_ids(headings, used)
    if collapsible:
        for sec in sections:
            sec["rest"] = wrap_recipes(soup, sec["rest"])
    assigned = assign_sections(
        page["slug"],
        sections,
        page["groups"],
        page.get("group_match", "exact"),
    )
    views = []
    buttons = []
    used_tabs = set()
    for index, (label, chunk) in enumerate(assigned, 1):
        tab_id = unique_id(slugify(label) or "tab", used_tabs)
        section = soup.new_tag("section")
        classes = ["view"]
        if index == 1:
            classes.append("active")
        section["class"] = classes
        section["id"] = "view-" + tab_id
        section["data-view"] = tab_id
        cards = []
        tab_headings = []
        if index == 1 and preamble and (long or not chunk):
            heading = soup.new_tag("h2")
            heading["id"] = "overview"
            heading["class"] = ["card-title"]
            heading.string = "Overview" if lang == "en" else "Przegląd"
            cards.append(make_card(soup, heading, preamble, []))
            tab_headings.append(heading)
        for sec_index, sec in enumerate(chunk):
            heading = sec["heading"]
            mark_card_title(heading)
            lead = []
            if index == 1 and sec_index == 0 and preamble and not long and chunk:
                lead = preamble
            cards.append(make_card(soup, heading, lead, sec["rest"]))
            tab_headings.append(heading)
        if len(tab_headings) >= 2:
            nav = soup.new_tag("nav")
            nav["class"] = ["section-nav"]
            nav["aria-label"] = "In this tab" if lang == "en" else "W tej zakładce"
            for heading in tab_headings:
                link = soup.new_tag("a", href="#" + heading["id"])
                link.string = heading.get_text(" ", strip=True)
                nav.append(link)
            section.append(nav)
        for card in cards:
            section.append(card)
        views.append(section)
        buttons.append((tab_id, f"{index}. {label}", index == 1))
    if len(buttons) > 5:
        raise SystemExit(f"{page['slug']}: built {len(buttons)} tabs; the maximum is 5")
    return views, buttons


def strip_intro_paragraph(root, intro):
    expected = " ".join(intro.split())
    for child in list(root.children):
        if getattr(child, "name", None) != "p":
            continue
        found = " ".join(child.get_text().split())
        if found != expected:
            raise SystemExit(
                "intro paragraph does not match the first body paragraph:\n" + found
            )
        child.decompose()
        return
    raise SystemExit("no paragraph to move into the intro")


def render_tabs(buttons, lang):
    tabs_label = "Primary sections" if lang == "en" else "Główne sekcje"
    parts = [f'    <nav class="tabs" role="tablist" aria-label="{tabs_label}">']
    for hid, label, active in buttons:
        classes = "tab-btn active" if active else "tab-btn"
        selected = "true" if active else "false"
        parts.append(
            f'      <button class="{classes}" data-tab="{html.escape(hid, quote=True)}" role="tab" type="button" aria-selected="{selected}">{html.escape(label)}</button>'
        )
    parts.append("    </nav>")
    return "\n".join(parts)


def steam_line(links):
    anchors = []
    for label, workshop_id in links:
        href = "https://steamcommunity.com/sharedfiles/filedetails/?id=" + workshop_id
        anchors.append(
            f'<a href="{html.escape(href, quote=True)}" target="_blank" rel="noopener noreferrer">{html.escape(label)}</a>'
        )
    return '<p class="wiki-steam">Steam Workshop: ' + ", ".join(anchors) + "</p>"


def actions_html(collapsible, lang):
    if not collapsible:
        return ""
    expand = "Expand All" if lang == "en" else "Rozwiń wszystko"
    collapse = "Collapse All" if lang == "en" else "Zwiń wszystko"
    return f"""
        <button type="button" class="btn" id="wiki-expand">{expand}</button>
        <button type="button" class="btn" id="wiki-collapse">{collapse}</button>"""


def render_page(page, views_html, buttons, h1_text, lang):
    title = h1_text or page["title"]
    iso, shown = page["published"]
    pill = page["steam"][0][0]
    slug = page["slug"]
    if lang == "en":
        html_lang = "en"
        assets = "../../assets"
        page_css = "mod-wiki.css"
        home_label = "Home"
        end_label = "Croc links"
        published_label = "Published"
        search_label = "Search this page"
        promo = PROMO
        switch = (
            f'<span aria-current="true" lang="en">EN</span> '
            f'<a href="../../pl/wiki/mods/{slug}.html" hreflang="pl" lang="pl">PL</a>'
        )
        en_href = f"{slug}.html"
        pl_href = f"../../pl/wiki/mods/{slug}.html"
    elif lang == "pl":
        html_lang = "pl"
        assets = "../../../assets"
        page_css = "../../../wiki/mods/mod-wiki.css"
        home_label = "Strona główna"
        end_label = "Linki Croc"
        published_label = "Opublikowano"
        shown = PL_PUBLISHED[iso]
        search_label = "Szukaj na tej stronie"
        promo = PROMO_PL
        switch = (
            f'<a href="../../../wiki/mods/{slug}.html" hreflang="en" lang="en">EN</a> '
            f'<span aria-current="true" lang="pl">PL</span>'
        )
        en_href = f"../../../wiki/mods/{slug}.html"
        pl_href = f"{slug}.html"
    else:
        raise SystemExit(f"unknown lang {lang}")
    alternates = (
        f'  <link rel="alternate" hreflang="en" href="{en_href}">\n'
        f'  <link rel="alternate" hreflang="pl" href="{pl_href}">\n'
        f'  <link rel="alternate" hreflang="x-default" href="{en_href}">\n'
    )
    doc = f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{html.escape(title)} | CrocProPlayer</title>
  <meta name="description" content="{html.escape(page["description"], quote=True)}">
{alternates}  <link rel="icon" type="image/png" href="{assets}/croc-logo.png">
  <link rel="stylesheet" href="{assets}/wiki-nav.css">
  <link rel="stylesheet" href="{page_css}">
  <script>document.documentElement.classList.add("js")</script>
</head>
<body class="mod-wiki-page">
<nav class="croc-bar croc-bar-top" aria-label="Croc">
<img src="{assets}/croc-logo.png" width="28" height="28" alt="">
<a href="../../project-zomboid.html">\u2190 Project Zomboid</a>
<a href="../../index.html">{home_label}</a>
<a href="https://www.youtube.com/@crocproplayer" target="_blank" rel="noopener noreferrer">YouTube</a>
<a href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">Twitch</a>
{switch}
</nav>
<header class="topbar">
  <div class="topbar-inner">
{promo}
    <div class="brand-row">
      <div class="brand">
        <div class="brand-icon" aria-hidden="true">{page["icon"]}</div>
        <div>
          <h1>{html.escape(title)}</h1>
          <div class="sub">{html.escape(page["intro"])}</div>
          <p class="wiki-published">{published_label}: <time datetime="{html.escape(iso, quote=True)}">{html.escape(shown)}</time></p>
        </div>
      </div>
      <div class="meta-pills">
        <span class="pill">{html.escape(pill)}</span>
      </div>
    </div>
{render_tabs(buttons, lang)}
  </div>
</header>
<main class="container">
  {steam_line(page["steam"])}
  <div class="controls-bar page-search">
    <label for="wiki-search">{search_label}</label>
    <input id="wiki-search" class="input search-input" type="search" placeholder="{search_label}">
    <span id="wiki-search-count" aria-live="polite"></span>{actions_html(page["collapsible"], lang)}
  </div>
  @@VIEWS@@
</main>
{page_js(lang, page["slug"])}
<nav class="croc-bar croc-bar-end" aria-label="{end_label}">
<a href="../../project-zomboid.html">\u2190 Project Zomboid</a>
<a href="../../index.html">{home_label}</a>
<a href="https://www.youtube.com/@crocproplayer" target="_blank" rel="noopener noreferrer">YouTube</a>
<a href="https://www.twitch.tv/crocproplayer" target="_blank" rel="noopener noreferrer">Twitch</a>
</nav>
</body>
</html>
"""
    return doc.replace("@@VIEWS@@", views_html)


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
        needle = squash_text(re.sub(r"\[([^\]]*)\]\(#[^)]*\)", r"\1", line).replace("**", "").replace("`", "").replace("*", ""))
        if len(needle) < 8:
            continue
        if needle not in page_text:
            missing.append(needle)
    if missing:
        preview = "\n".join(missing[:12])
        raise SystemExit(f"{slug}: {len(missing)} source lines missing from the page:\n{preview}")


RV_HOW_HTML = """
<h3>How the mod works</h3>
<p>The interior is a separate room on a hidden part of the map. Entering teleports you into that room. Leaving teleports you back to the vehicle.</p>
<p>To get in, stand behind the trunk on some vehicles, or sit in a seat on others. Press V to open the radial menu and choose "Get In To RV". When entry is through the trunk, the trunk must not be locked.</p>
<p>To get out, right-click and choose "Get Out From RV" at the bottom of the menu. If you entered from a seat, you are put back into that seat when you leave.</p>
<p>Power: a generator on the roof powers the interior and depends on the vehicle's battery. A trailer looks for a nearby vehicle with a battery to get power.</p>
<p>Water: rain barrels on the RV roof fill when it rains. A sink interior has a roof rain collector that can be plumbed.</p>
<p>Each interior type has a fixed number of room slots. In the base mod each of the 7 types has 38 slots. A vehicle gets a free slot of its type. The entry option is not offered when that vehicle has no room and every slot of its type is already used. With RV Interior Manager, assigning fails with "No free rooms" when none are free.</p>
<p>An admin can Dissociate a vehicle in RV Interior Manager, which frees its room. The sandbox option Auto-Dissociate After Idle Days starts at 0, which is off. Set above 0 and it frees rooms that were not entered for that many real days. The check runs when the world loads and about every 60 minutes. If a player dismantles the vehicle with a blowtorch, or an admin deletes the vehicle, its room is also freed, but the contents of the room remain. A freed room can be linked to another vehicle on its own when a player enters a vehicle that has no room, if Require Admin to Associate Rooms is off. An admin can also link one by hand with Associate, using a random room or a chosen room.</p>
<p>Because the interior is a room, the game occasionally spawns random zombies inside. This is rare, but it happens. When you leave, the mod removes zombies standing within 5 tiles just outside the interior, and dead bodies in and around it.</p>
"""

RV_HOW_HTML_PL = """
<h3>Jak działa mod</h3>
<p>Wnętrze to osobne pomieszczenie na ukrytej części mapy. Wejście teleportuje cię do tego pomieszczenia. Wyjście teleportuje cię z powrotem do pojazdu.</p>
<p>Żeby wejść, na niektórych pojazdach stań za bagażnikiem, a na innych usiądź na siedzeniu. Naciśnij V, żeby otworzyć menu radialne, i wybierz "Get In To RV". Gdy wchodzisz przez bagażnik, bagażnik nie może być zamknięty.</p>
<p>Żeby wyjść, kliknij prawym przyciskiem i wybierz "Get Out From RV" na dole menu. Jeśli wszedłeś z siedzenia, przy wyjściu wracasz na to siedzenie.</p>
<p>Prąd: generator na dachu zasila wnętrze i zależy od akumulatora pojazdu. Przyczepa szuka pobliskiego pojazdu z akumulatorem, żeby dostać prąd.</p>
<p>Woda: beczki na deszczówkę na dachu RV napełniają się, gdy pada. Wnętrze ze zlewem ma na dachu kolektor deszczówki, który można podłączyć do instalacji.</p>
<p>Każdy typ wnętrza ma stałą liczbę miejsc na pomieszczenia. W podstawowym modzie każdy z 7 typów ma 38 miejsc. Pojazd dostaje wolne miejsce swojego typu. Opcja wejścia nie jest oferowana, gdy ten pojazd nie ma pomieszczenia, a wszystkie miejsca jego typu są już zajęte. W RV Interior Manager przypisanie kończy się komunikatem "No free rooms", gdy żadne nie jest wolne.</p>
<p>Admin może użyć Dissociate na pojeździe w RV Interior Manager, co zwalnia jego pomieszczenie. Opcja sandboxa Auto-Dissociate After Idle Days startuje od 0, czyli jest wyłączona. Ustawiona powyżej 0 zwalnia pomieszczenia, do których nikt nie wchodził przez tyle rzeczywistych dni. Sprawdzenie uruchamia się przy wczytaniu świata i mniej więcej co 60 minut. Jeśli gracz rozbiera pojazd palnikiem, albo admin usuwa pojazd, jego pomieszczenie też zostaje zwolnione, ale zawartość pomieszczenia zostaje. Zwolnione pomieszczenie może samo połączyć się z innym pojazdem, gdy gracz wchodzi do pojazdu bez pomieszczenia, jeśli Require Admin to Associate Rooms jest wyłączone. Admin może też połączyć je ręcznie przez Associate, losowym pomieszczeniem albo wybranym.</p>
<p>Ponieważ wnętrze jest pomieszczeniem, gra od czasu do czasu tworzy w środku losowe zombie. To rzadkie, ale się zdarza. Gdy wychodzisz, mod usuwa zombie stojące w odległości do 5 kratek tuż na zewnątrz wnętrza oraz ciała w nim i wokół niego.</p>
"""


RV_VEHICLE_SRC = SRC / "rv-vehicles.en.md"
RV_SIZE_CHIPS = tuple(sorted((
    "2 x 2",
    "2 x 3",
    "2 x 4",
    "3 x 2",
    "3 x 3",
    "3 x 4",
    "3 x 5",
    "3 x 7",
    "4 x 5",
    "4 x 6",
    "4 x 7",
    "4 x 8",
    "4 x 11",
    "4 x 12",
), key=lambda label: (int(label.split(" x ")[0]) * int(label.split(" x ")[1]), int(label.split(" x ")[0]), int(label.split(" x ")[1]))))
RV_GROUP_COUNTS = {"Other mod": 9, "Vanilla": 98, "KI5": 57}
RV_KI5_IDS = (
    "2566953935",
    "2625625421",
    "2952802178",
    "2969343830",
    "3110911330",
    "3330403100",
    "3570973322",
    "3614034284",
    "3670064951",
)
RV_AUTHOR_BY_ID = {workshop_id: "KI5" for workshop_id in RV_KI5_IDS}
RV_AUTHOR_BY_ID.update({
    "3403314193": "iBrRus, Beathoven",
    "3409472393": "Lexx, Wipe, Beathoven",
    "3429308511": "喵了个球（Working！）",
    "3649632887": "ressam",
    "3683878228": "Filibuster Rhymes, NWBear",
})
RV_AUTHOR_COUNTS = {
    "The Indie Stone": 98,
    "KI5": 57,
    "iBrRus, Beathoven": 2,
    "Lexx, Wipe, Beathoven": 3,
    "喵了个球（Working！）": 1,
    "ressam": 1,
    "Filibuster Rhymes, NWBear": 2,
}
RV_KI5_PROFILE = "https://steamcommunity.com/id/KI5/myworkshopfiles/?appid=108600"
RV_LINK_RE = re.compile(r"^\[(.*)\]\((https?://[^)\s]+)\)$")
RV_RULE_RE = re.compile(r":?-{3,}:?")


def _rv_workshop_id(url, line_no):
    match = re.search(r"[?&]id=(\d+)", url)
    if not match:
        raise SystemExit(f"rv vehicles: no workshop id line {line_no}: {url}")
    return match.group(1)


def load_rv_vehicles():
    path = RV_VEHICLE_SRC
    if not path.is_file():
        raise SystemExit(f"rv vehicles: missing {path}")
    group = None
    size = None
    width = None
    length = None
    rows = []
    seen_header = False
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## "):
            title = line[3:].strip()
            seen_header = False
            if title == "4 x 12":
                group = "Other mod"
                width, length = 4, 12
                size = "4 x 12"
            elif title == "Other mods":
                group = "Other mod"
                size = None
                width = length = None
            elif title == "Vanilla":
                group = "Vanilla"
                size = None
                width = length = None
            elif title == "KI5":
                group = "KI5"
                size = None
                width = length = None
            else:
                raise SystemExit(f"rv vehicles: unknown section {title!r} line {line_no}")
            continue
        if line.startswith("### "):
            title = line[4:].strip()
            if group not in ("Vanilla", "KI5", "Other mod"):
                raise SystemExit(f"rv vehicles: size heading outside Vanilla/KI5/Other mods line {line_no}")
            match = re.fullmatch(r"(\d+)\s*x\s*(\d+)", title)
            if not match:
                raise SystemExit(f"rv vehicles: bad size heading {title!r} line {line_no}")
            width = int(match.group(1))
            length = int(match.group(2))
            size = f"{width} x {length}"
            seen_header = False
            continue
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells and all(RV_RULE_RE.fullmatch(cell) for cell in cells):
            continue
        if cells and cells[0] == "Name":
            if cells != ["Name", "Mod", "Alone", "Script"]:
                raise SystemExit(f"rv vehicles: unexpected header {cells!r} line {line_no}")
            if size is None:
                raise SystemExit(f"rv vehicles: table before a size line {line_no}")
            seen_header = True
            continue
        if not seen_header:
            raise SystemExit(f"rv vehicles: row before header line {line_no}")
        if group is None or size is None or width is None or length is None:
            raise SystemExit(f"rv vehicles: row without group or size line {line_no}")
        if len(cells) != 4:
            raise SystemExit(f"rv vehicles: expected 4 cells, got {len(cells)} line {line_no}")
        name, mod_cell, alone, script_cell = cells
        if not name or not alone:
            raise SystemExit(f"rv vehicles: empty name or alone line {line_no}")
        script_match = re.fullmatch(r"`([^`]+)`", script_cell)
        if not script_match:
            raise SystemExit(f"rv vehicles: script not in backticks line {line_no}: {script_cell!r}")
        script = script_match.group(1)
        if mod_cell == "Vanilla":
            mod_name, mod_url = "Vanilla", None
            workshop_id = None
            author = "The Indie Stone"
        else:
            link = RV_LINK_RE.fullmatch(mod_cell)
            if not link:
                raise SystemExit(f"rv vehicles: bad mod cell line {line_no}: {mod_cell!r}")
            mod_name = link.group(1)
            if mod_name.startswith("[["):
                mod_name = mod_name[1:]
            mod_url = link.group(2)
            if not mod_name:
                raise SystemExit(f"rv vehicles: empty mod name line {line_no}")
            workshop_id = _rv_workshop_id(mod_url, line_no)
            if workshop_id not in RV_AUTHOR_BY_ID:
                raise SystemExit(f"rv vehicles: unknown workshop id {workshop_id} line {line_no}")
            author = RV_AUTHOR_BY_ID[workshop_id]
        rows.append(
            {
                "name": name,
                "mod": mod_name,
                "url": mod_url,
                "workshop_id": workshop_id,
                "author": author,
                "group": group,
                "size": size,
                "width": width,
                "length": length,
                "area": width * length,
                "alone": alone,
                "script": script,
            }
        )
    counts = {}
    scripts = []
    sizes = set()
    seen = set()
    dupes = []
    for row in rows:
        counts[row["group"]] = counts.get(row["group"], 0) + 1
        sizes.add(row["size"])
        script = row["script"]
        scripts.append(script)
        if script in seen:
            dupes.append(script)
        seen.add(script)
    if counts != RV_GROUP_COUNTS:
        raise SystemExit(f"rv vehicles: group counts {counts}, expected {RV_GROUP_COUNTS}")
    author_counts = {}
    seen_ids = set()
    for row in rows:
        author_counts[row["author"]] = author_counts.get(row["author"], 0) + 1
        if row["workshop_id"]:
            seen_ids.add(row["workshop_id"])
    if author_counts != RV_AUTHOR_COUNTS:
        raise SystemExit(f"rv vehicles: author counts {author_counts}, expected {RV_AUTHOR_COUNTS}")
    if seen_ids != set(RV_AUTHOR_BY_ID):
        missing = sorted(set(RV_AUTHOR_BY_ID) - seen_ids)
        extra = sorted(seen_ids - set(RV_AUTHOR_BY_ID))
        raise SystemExit(f"rv vehicles: workshop id mismatch missing={missing} extra={extra}")
    if dupes or len(scripts) != len(seen):
        raise SystemExit(f"rv vehicles: duplicate scripts: {dupes}")
    if sizes != set(RV_SIZE_CHIPS):
        missing = [label for label in RV_SIZE_CHIPS if label not in sizes]
        extra = sorted(sizes - set(RV_SIZE_CHIPS))
        raise SystemExit(f"rv vehicles: size mismatch missing={missing} extra={extra}")
    for row in rows:
        if row["script"] == "Base.ArmoredMotorhome" and row["mod"] != "[B42] Doomsday MotorHome":
            raise SystemExit(f"rv vehicles: Doomsday mod text {row['mod']!r}")
    rows.sort(key=lambda row: (row["area"], row["width"], row["name"].casefold(), row["script"]))
    return rows


def _rv_paragraph(soup, text):
    para = soup.new_tag("p")
    para.string = text
    return para


def _rv_chip(soup, label, attr, value, pressed):
    button = soup.new_tag("button")
    button["type"] = "button"
    classes = ["chip", "active"] if pressed else ["chip"]
    button["class"] = classes
    button["aria-pressed"] = "true" if pressed else "false"
    button[attr] = value
    button.string = label
    return button


def _rv_external(soup, href, text):
    anchor = soup.new_tag("a", href=href)
    anchor["target"] = "_blank"
    anchor["rel"] = "noopener noreferrer"
    anchor.string = text
    return anchor


def inject_rv_vehicles(root, soup, lang):
    if lang == "en":
        admin_heading = "What an admin can do"
        section_heading = "Vehicles with an interior"
        intro = "The 4 x 12 room is the largest. In this list, no vanilla vehicle and no KI5 vehicle uses it. Its vehicles are seven trailers and one motorhome from other authors. The base RV mod also gives the '88 Navistar box trucks and the '88 W900 a 4 x 12 room, and Expansion Part 2 moves those trucks to a 3 x 11 room. Those '88 trucks are not included in this list."
        browse_lead = "Browse "
        browse_link = "all of KI5's Project Zomboid Workshop items"
        author_aria = "Author"
        author_chips = (
            ("All authors", "all", True),
            ("The Indie Stone", "The Indie Stone", False),
            ("KI5", "KI5", False),
            ("Other authors", "other", False),
        )
        size_aria = "Room size"
        all_sizes = "All sizes"
        headers = (
            ("Name", None),
            ("Mod", None),
            ("Author", None),
            ("Room size", "size"),
            ("Alone", None),
            ("Script", None),
        )
        alone_labels = None
    elif lang == "pl":
        admin_heading = "Co może zrobić admin"
        section_heading = "Pojazdy z wnętrzem"
        intro = "Pomieszczenie 4 x 12 jest największe. Na tej liście nie korzysta z niego żaden pojazd z podstawowej gry ani żaden pojazd KI5. Korzysta z niego siedem przyczep i jeden kamper od innych autorów. Podstawowy mod RV przypisuje też ciężarówki skrzyniowe '88 Navistar i '88 W900 do pomieszczenia 4 x 12, a Expansion Part 2 przenosi te ciężarówki do pomieszczenia 3 x 11. Tych ciężarówek '88 nie ma na tej liście."
        browse_lead = "Przeglądaj "
        browse_link = "wszystkie mody KI5 do Project Zomboid w Workshop"
        author_aria = "Autor"
        author_chips = (
            ("Wszyscy autorzy", "all", True),
            ("The Indie Stone", "The Indie Stone", False),
            ("KI5", "KI5", False),
            ("Inni autorzy", "other", False),
        )
        size_aria = "Rozmiar pomieszczenia"
        all_sizes = "Wszystkie rozmiary"
        headers = (
            ("Nazwa", None),
            ("Mod", None),
            ("Autor", None),
            ("Rozmiar pomieszczenia", "size"),
            ("Gra solo", None),
            ("Skrypt", None),
        )
        alone_labels = {"Rear door": "Tylne drzwi", "Sit inside": "Usiądź w środku"}
    else:
        raise SystemExit(f"rv vehicles: unknown lang {lang}")
    rows = load_rv_vehicles()
    target = None
    for heading in root.find_all("h2"):
        if heading.get_text(" ", strip=True) == admin_heading:
            target = heading
            break
    if target is None:
        raise SystemExit(f"rv-interior-rules: missing heading {admin_heading}")
    nodes = []
    heading = soup.new_tag("h2")
    heading.string = section_heading
    nodes.append(heading)
    nodes.append(_rv_paragraph(soup, intro))
    ki5 = soup.new_tag("p")
    ki5.append(browse_lead)
    ki5.append(_rv_external(soup, RV_KI5_PROFILE, browse_link))
    ki5.append(".")
    nodes.append(ki5)
    filters = soup.new_tag("div")
    filters["id"] = "rv-vehicle-filters"
    group_row = soup.new_tag("div")
    group_row["class"] = ["chips"]
    group_row["role"] = "group"
    group_row["aria-label"] = author_aria
    for label, value, pressed in author_chips:
        group_row.append(_rv_chip(soup, label, "data-rv-author", value, pressed))
    filters.append(group_row)
    size_row = soup.new_tag("div")
    size_row["class"] = ["chips"]
    size_row["role"] = "group"
    size_row["aria-label"] = size_aria
    size_row.append(_rv_chip(soup, all_sizes, "data-rv-size", "all", True))
    for label in RV_SIZE_CHIPS:
        size_row.append(_rv_chip(soup, label, "data-rv-size", label, False))
    filters.append(size_row)
    count = soup.new_tag("p")
    count["id"] = "rv-vehicle-count"
    count["aria-live"] = "polite"
    if lang == "pl":
        count.string = f"{len(rows)} z {len(rows)} pojazdów"
    else:
        count.string = f"{len(rows)} of {len(rows)} vehicles"
    filters.append(count)
    nodes.append(filters)
    table = soup.new_tag("table")
    table["id"] = "rv-vehicles"
    thead = soup.new_tag("thead")
    head_row = soup.new_tag("tr")
    for label, sort_key in headers:
        cell = soup.new_tag("th")
        cell.string = label
        if sort_key:
            cell["data-sort"] = sort_key
        head_row.append(cell)
    thead.append(head_row)
    table.append(thead)
    tbody = soup.new_tag("tbody")
    for row in rows:
        tr = soup.new_tag("tr")
        tr["data-author"] = row["author"]
        tr["data-size"] = row["size"]
        tr["data-area"] = str(row["area"])
        tr["data-width"] = str(row["width"])
        name_td = soup.new_tag("td")
        name_td.string = row["name"]
        tr.append(name_td)
        mod_td = soup.new_tag("td")
        if row["url"]:
            mod_td.append(_rv_external(soup, row["url"], row["mod"]))
        else:
            mod_td.string = row["mod"]
        tr.append(mod_td)
        author_td = soup.new_tag("td")
        author_td.string = row["author"]
        tr.append(author_td)
        size_td = soup.new_tag("td")
        size_td.string = row["size"]
        tr.append(size_td)
        alone_td = soup.new_tag("td")
        alone = row["alone"]
        if alone_labels is not None:
            if alone not in alone_labels:
                raise SystemExit(f"rv vehicles: no Polish alone label for {alone!r}")
            alone = alone_labels[alone]
        alone_td.string = alone
        tr.append(alone_td)
        script_td = soup.new_tag("td")
        code = soup.new_tag("code")
        code.string = row["script"]
        script_td.append(code)
        tr.append(script_td)
        tbody.append(tr)
    table.append(tbody)
    nodes.append(table)
    for node in nodes:
        target.insert_before(node)


def inject_rv_how(root, lang):
    html_text = RV_HOW_HTML if lang == "en" else RV_HOW_HTML_PL
    wrapper = BeautifulSoup('<div id="rv-how">' + html_text + "</div>", "html.parser")
    box = wrapper.select_one("#rv-how")
    first = root.find("table")
    if first is None or box is None:
        raise SystemExit("rv-interior-rules: mods table missing, cannot add How the mod works")
    for node in list(box.contents):
        if isinstance(node, NavigableString) and not str(node).strip():
            continue
        first.insert_before(node)


def fix_fragment_links(page_html):
    soup = BeautifulSoup(page_html, "html.parser")
    ids = {el.get("id") for el in soup.find_all(id=True)}
    for anchor in soup.find_all("a", href=True):
        href = anchor["href"]
        if not href.startswith("#") or len(href) < 2:
            continue
        target = href[1:]
        if target in ids:
            continue
        folded = slugify(target)
        if folded in ids:
            page_html = page_html.replace('href="#' + target + '"', 'href="#' + folded + '"')
    return page_html


def build_one(page, lang):
    source = Path(page["source"])
    raw = source.read_text(encoding="utf-8")
    replaced, heading_n, other_n = replace_em_dashes(raw)
    fragment = convert_markdown(loosen_lists(replaced))
    soup = BeautifulSoup('<div id="md-root">' + fragment + "</div>", "html.parser")
    root = soup.select_one("#md-root")
    linkify_urls(root)
    mark_external_links(root)
    mark_warnings(root)
    if page["slug"] == "rv-interior-rules":
        inject_rv_how(root, lang)
        inject_rv_vehicles(root, soup, lang)
    h1_text = None
    for child in list(root.children):
        if getattr(child, "name", None) == "h1":
            h1_text = child.get_text(" ", strip=True)
            child.decompose()
            break
    if page["strip_first_paragraph"]:
        strip_intro_paragraph(root, page["intro"])
    enhance_tables(root, soup, lang)
    if page["slug"] == "rv-interior-rules" and lang == "pl":
        translate_rv_pl_table_headers(root)
    preamble, sections = take_nodes(root)
    views, buttons = build_views(soup, preamble, sections, page, lang)
    views_html = "\n".join(str(view) for view in views)
    page_html = render_page(page, views_html, buttons, h1_text, lang)
    if lang == "pl":
        page_html = fix_fragment_links(page_html)
    faithful_source = replaced
    if page["slug"] == "rv-interior-rules" and lang == "pl":
        faithful_source = rv_pl_source_without_translated_headers(replaced)
    assert_faithful(page["slug"], faithful_source, page_html)
    if page["strip_first_paragraph"]:
        assert_faithful(page["slug"], page["intro"], page_html)
    if page_html.count("<h1") != 1:
        raise SystemExit(f"{page['slug']}: expected one h1, found {page_html.count('<h1')}")
    if f'datetime="{page["published"][0]}"' not in page_html:
        raise SystemExit(f"{page['slug']}: publication date missing")
    if EM in page_html:
        raise SystemExit(f"{page['slug']} ({lang}): em dash in output")
    return page_html, heading_n, other_n


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    out_pl = ROOT / "pl" / "wiki" / "mods"
    out_pl.mkdir(parents=True, exist_ok=True)
    total_h = 0
    total_o = 0
    for page in PAGES:
        for lang, dest_dir in (("en", OUT), ("pl", out_pl)):
            local = page if lang == "en" else {**page, **page["pl"]}
            source = Path(local["source"])
            if not source.is_file():
                print(f"skip {local['slug']} ({lang}): source does not exist: {source}")
                continue
            page_html, heading_n, other_n = build_one(local, lang)
            dest = dest_dir / f"{local['slug']}.html"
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
