from datetime import date
import os
import re

BASE_URL = "https://www.multitoolshub.co.in/"
TODAY = date.today().isoformat()
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

EXCLUDED_BLOG_POSTS = {
    'best-online-pdf-tools-free.html',
    'best-pdf-tools-free.html',
    'best-productivity-tools-2025.html',
    'best-productivity-tools-daily-use.html',
    'free-image-editing-2025.html',
    'free-image-editing-tools-online.html',
    'free-tools-students-2025.html',
    'how-to-remove-background-online.html',
    'top-ai-tools-2025.html',
}

def is_indexable_html(abs_path):
    """Return True if the HTML file is live, indexable, and has a valid canonical."""
    if not os.path.isfile(abs_path):
        return False
    txt = open(abs_path, encoding='utf-8', errors='ignore').read()
    if re.search(r'<meta[^>]+name=["\']robots["\'][^>]+noindex', txt, re.I):
        return False
    if re.search(r'<meta[^>]+http-equiv\s*=\s*["\']refresh["\']', txt, re.I):
        return False
    if not re.search(r'<link[^>]+rel=["\']canonical["\'][^>]*>', txt, re.I):
        return False
    return True

core_pages = [
    ("index.html", "", "1.0"),
    ("games.html", "games.html", "0.9"),
    ("about.html", "about.html", "0.8"),
    ("privacy.html", "privacy.html", "0.8"),
    ("contact.html", "contact.html", "0.8"),
    ("terms.html", "terms.html", "0.8"),
    ("disclaimer.html", "disclaimer.html", "0.8"),
    ("sitemap.html", "sitemap.html", "0.7"),
]

seen_urls = set()
sitemap_entries = []

def add_entry(url_path, priority):
    full_url = f"{BASE_URL}{url_path}"
    if full_url not in seen_urls:
        seen_urls.add(full_url)
        sitemap_entries.append(
            f"<url><loc>{full_url}</loc><lastmod>{TODAY}</lastmod><priority>{priority}</priority></url>"
        )

for file_rel, url_rel, priority in core_pages:
    if is_indexable_html(os.path.join(ROOT_DIR, file_rel)):
        add_entry(url_rel, priority)

for folder in ["tools", "blog", "games"]:
    dir_path = os.path.join(ROOT_DIR, folder)
    if not os.path.exists(dir_path):
        continue
    collected = []
    for root, _, files in os.walk(dir_path):
        for file in sorted(files):
            if not file.endswith(".html"):
                continue
            if folder == "blog" and file in EXCLUDED_BLOG_POSTS:
                continue
            abs_file = os.path.join(root, file)
            if not is_indexable_html(abs_file):
                continue
            rel_path = os.path.relpath(abs_file, ROOT_DIR).replace(os.sep, '/')
            collected.append(rel_path)
    for rel_path in sorted(collected):
        clean_path = f"{rel_path[:-10]}" if rel_path.endswith("/index.html") else rel_path
        priority = "0.8" if folder == "games" else ("0.7" if folder == "blog" else "0.6")
        add_entry(clean_path, priority)

newline_indent = "\n  "
sitemap_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  {newline_indent.join(sitemap_entries)}
</urlset>
"""

with open(os.path.join(ROOT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap_content)

print(f"Sitemap generated successfully with {len(sitemap_entries)} URLs (lastmod={TODAY}).")
