from datetime import date
import os

BASE_URL = "https://www.multitoolshub.co.in/"
TODAY = date.today().isoformat()
ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

THIN_POSTS = {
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

core_pages = [
    ("", "1.0"),
    ("games.html", "0.9"),
    ("about.html", "0.8"),
    ("privacy.html", "0.8"),
    ("contact.html", "0.8"),
    ("terms.html", "0.8"),
    ("disclaimer.html", "0.8"),
]

sitemap_entries = []
for page, priority in core_pages:
    check_file = "index.html" if page == "" else page
    if os.path.exists(os.path.join(ROOT_DIR, check_file)):
        sitemap_entries.append(
            f"<url><loc>{BASE_URL}{page}</loc><lastmod>{TODAY}</lastmod><priority>{priority}</priority></url>"
        )

for folder in ["tools", "blog", "games"]:
    dir_path = os.path.join(ROOT_DIR, folder)
    if not os.path.exists(dir_path):
        continue
    collected = []
    for root, _, files in os.walk(dir_path):
        for file in sorted(files):
            if not file.endswith(".html"):
                continue
            if folder == "blog" and file in THIN_POSTS:
                continue
            rel_path = os.path.relpath(os.path.join(root, file), ROOT_DIR).replace(os.sep, '/')
            collected.append(rel_path)
    for rel_path in sorted(collected):
        clean_path = "blog/" if rel_path == "blog/index.html" else rel_path
        url = f"{BASE_URL}{clean_path}"
        priority = "0.8" if folder == "games" else ("0.7" if folder == "blog" else "0.6")
        sitemap_entries.append(
            f"<url><loc>{url}</loc><lastmod>{TODAY}</lastmod><priority>{priority}</priority></url>"
        )

newline_indent = "\n  "
sitemap_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  {newline_indent.join(sitemap_entries)}
</urlset>
"""

with open(os.path.join(ROOT_DIR, "sitemap.xml"), "w", encoding="utf-8") as f:
    f.write(sitemap_content)

print(f"Sitemap generated successfully with {len(sitemap_entries)} URLs (lastmod={TODAY}).")
