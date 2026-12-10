"""
update_home_persp.py
--------------------
Lit assets/perspectives.json, extrait les 3 articles les plus recents
et met a jour le bloc persp-teaser-grid dans fr/index.html et en/index.html
avec du HTML statique pur.

Usage : python update_home_persp.py
A executer avant chaque commit lors de l'ajout d'un nouvel article.
"""

import json
import re
from datetime import datetime
from pathlib import Path

ROOT      = Path(__file__).parent
JSON_PATH = ROOT / "assets" / "perspectives.json"
FR_HOME   = ROOT / "fr" / "index.html"
EN_HOME   = ROOT / "en" / "index.html"


def parse_date(article):
    """Convertit la date EN en objet datetime pour tri."""
    try:
        return datetime.strptime(article["date_en"], "%b %d, %Y")
    except ValueError:
        return datetime.min


def iso_date(article):
    """Date ISO (YYYY-MM-DD) pour data-pub-date — lue par main.js (masquage > 15 j)."""
    d = parse_date(article)
    return "" if d == datetime.min else d.strftime("%Y-%m-%d")


def build_card_fr(article):
    sub = article.get("subtitle_fr", "")
    title_html = article["title_fr"] + (f'<br><em>{sub}</em>' if sub else "")
    img = article.get("image_fr", "")
    alt = article.get("alt_fr", "")
    img_tag = f'        <img src="{img}" alt="{alt}" class="persp-card-img" width="800" height="420" loading="lazy"/>\n' if img else ""
    return (
        f'      <a class="persp-teaser-card" href="/fr/perspectives/{article["slug_fr"]}.html">\n'
        f'{img_tag}'
        f'        <div class="persp-teaser-card-body">\n'
        f'          <div class="persp-card-date" data-pub-date="{iso_date(article)}">{article["date_fr"]}</div>\n'
        f'          <span class="persp-card-tag">{article["tags_fr"]}</span>\n'
        f'          <div class="persp-card-title">{title_html}</div>\n'
        f'          <p class="persp-card-excerpt">{article["excerpt_fr"]}</p>\n'
        f'        </div>\n'
        f'      </a>'
    )


def build_card_en(article):
    sub = article.get("subtitle_en", "")
    title_html = article["title_en"] + (f'<br><em>{sub}</em>' if sub else "")
    img = article.get("image_en", "")
    alt = article.get("alt_en", "")
    img_tag = f'        <img src="{img}" alt="{alt}" class="persp-card-img" width="800" height="420" loading="lazy"/>\n' if img else ""
    return (
        f'      <a class="persp-teaser-card" href="/en/perspectives/{article["slug_en"]}.html">\n'
        f'{img_tag}'
        f'        <div class="persp-teaser-card-body">\n'
        f'          <div class="persp-card-date" data-pub-date="{iso_date(article)}">{article["date_en"]}</div>\n'
        f'          <span class="persp-card-tag">{article["tags_en"]}</span>\n'
        f'          <div class="persp-card-title">{title_html}</div>\n'
        f'          <p class="persp-card-excerpt">{article["excerpt_en"]}</p>\n'
        f'        </div>\n'
        f'      </a>'
    )


def update_home(html_path, cards_html):
    content = html_path.read_text(encoding="utf-8")
    # Ancrer la fermeture en debut de ligne (^) pour eviter de matcher
    # "    </div>" a l'interieur d'une ligne avec plus d'espaces (ex: "        </div>")
    pattern = r'(<div class="persp-teaser-grid">)(.*?)(^    </div>)'
    replacement = f'\\1\n{cards_html}\n\\3'
    new_content, n = re.subn(pattern, replacement, content, flags=re.DOTALL | re.MULTILINE)
    if n == 0:
        print(f"  [!] Bloc persp-teaser-grid introuvable dans {html_path.name} — aucune modification.")
    elif new_content == content:
        print(f"  [=] {html_path.name} : deja a jour, rien a faire.")
    else:
        html_path.write_text(new_content, encoding="utf-8")
        print(f"  [OK] {html_path.name} mis a jour.")


def en_file_exists(article):
    """Retourne True si le fichier EN de l'article existe deja sur le disque."""
    en_path = ROOT / "en" / "perspectives" / f"{article['slug_en']}.html"
    return en_path.exists()


def main():
    articles = [a for a in json.loads(JSON_PATH.read_text(encoding="utf-8")) if not a.get("draft")]
    # A date egale, l'entree la plus loin dans le JSON (la plus recente) passe devant.
    top3 = [a for _, a in sorted(enumerate(articles), key=lambda ia: (parse_date(ia[1]), ia[0]), reverse=True)]
    # Un article marque "pinned" dans perspectives.json passe en tete (decision de Robin du 2026-12-10).
    top3 = ([a for a in top3 if a.get("pinned")] + [a for a in top3 if not a.get("pinned")])[:3]

    print("3 articles selectionnes (les plus recents) :")
    for a in top3:
        print(f"  {a['date_en']:15}  {a['title_en']}")

    # Home FR : toujours les 3 plus recents
    print()
    update_home(FR_HOME, "\n".join(build_card_fr(a) for a in top3))

    # Home EN : uniquement les articles dont le fichier EN existe
    top3_en = [a for a in top3 if en_file_exists(a)]
    skipped  = [a for a in top3 if not en_file_exists(a)]

    if skipped:
        print("  [INFO] Articles ignores sur home EN (fichier EN absent) :")
        for a in skipped:
            print(f"         - {a['slug_en']}.html")

    if top3_en:
        update_home(EN_HOME, "\n".join(build_card_en(a) for a in top3_en))
    else:
        print("  [!] Aucun article EN disponible — home EN non modifiee.")

    print("\nTermine. Verifiez visuellement fr/ et en/ avant de commiter.")


if __name__ == "__main__":
    main()
