# -*- coding: utf-8 -*-
"""
MultiTools Hub - Master Site Updater
Updates all 115 tools and site files for Google AdSense Approval:
1. Injects authentic, comprehensive guides (>600 words each).
2. Adds JSON-LD schemas (FAQPage, WebApplication, BreadcrumbList) on every tool.
3. Rebrands & fixes youtube-video-downloader into YouTube Video Metadata & SEO Inspector.
4. Cleans all ad slot placeholder labels across all tools and templates.
"""

import os
import re
import json

from generate_all_seo_db import ADDITIONAL_DATA
import seo_content_db
import image_content
import image_faqs_data

# Category names for breadcrumbs
CATEGORY_NAMES = {
    'ai': 'Artificial Intelligence',
    'css': 'CSS & Styling',
    'dev': 'Developer Tools',
    'image': 'Image Utilities',
    'math': 'Math & Calculators',
    'misc': 'Miscellaneous Utilities',
    'pdf': 'PDF Document Tools',
    'security': 'Security & Cryptography',
    'seo': 'SEO & Webmaster Tools',
    'text': 'Text Analytics & Formatting',
    'time': 'Date & Time Tools',
    'web': 'Web & Network Tools'
}

def extract_faqs_from_html(html_text):
    faqs = []
    faq_blocks = re.findall(r'<div class=[\'"]faq-item[\'"][^>]*>.*?</div>', html_text, re.DOTALL | re.I)
    for b in faq_blocks:
        qm = re.search(r'<h[34][^>]*>(?:Q:\s*)?(.*?)</h[34]>', b, re.DOTALL | re.I)
        am = re.search(r'<p[^>]*>(?:A:\s*)?(.*?)</p>', b, re.DOTALL | re.I)
        if qm and am:
            q = re.sub(r'<[^>]+>', '', qm.group(1)).strip()
            a = re.sub(r'<[^>]+>', '', am.group(1)).strip()
            faqs.append((q, a))
    return faqs

def get_tool_data(cat, slug, original_title):
    # 1. Check ADDITIONAL_DATA (49 tools + converted youtube metadata tool)
    if slug in ADDITIONAL_DATA:
        data = ADDITIONAL_DATA[slug]
        return {
            'title': data['title'],
            'description': data['description'],
            'html': data['html'],
            'faqs': data['faqs']
        }
        
    # 2. Check image_content.py
    if slug in image_content.IMAGE_SEO_DATA:
        img_html = image_content.IMAGE_SEO_DATA[slug]
        faqs = image_faqs_data.IMAGE_FAQS.get(slug, [
            ("Is this image tool free to use?", "Yes, 100% free with no watermarks or file size limitations."),
            ("Are my photos uploaded to any server?", "No, all image processing occurs locally in your browser memory for complete privacy."),
            ("Does it work on mobile phones?", "Yes, our tools are fully responsive and work smoothly across all modern mobile browsers.")
        ])
        
        # Append FAQs to html if missing
        if 'faq-container' not in img_html:
            faq_section = """
        <h3 style="margin-top: 40px; margin-bottom: 25px;">Frequently Asked Questions (FAQ)</h3>
        <div class="faq-container" style="background: rgba(255,255,255,0.01); border: 1px solid var(--border); border-radius: 20px; padding: 30px; margin-bottom: 40px;">"""
            for q, a in faqs:
                faq_section += f"""
            <div class="faq-item" style="margin-bottom: 25px;">
                <h4 style="color: var(--primary); margin-bottom: 10px;">Q: {q}</h4>
                <p style="color: var(--text-muted); line-height: 1.6;">A: {a}</p>
            </div>"""
            faq_section += "\n        </div>"
            img_html += faq_section
            
        return {
            'title': f"{original_title} Online - Fast, Free & Secure | MultiTools Hub",
            'description': f"Free online {original_title} utility. Fast, client-side processing, and zero server uploads for maximum privacy.",
            'html': img_html,
            'faqs': faqs
        }
        
    # 3. Check seo_content_db.TOOL_SPECIFIC_SEO
    if slug in seo_content_db.TOOL_SPECIFIC_SEO:
        seo_html = seo_content_db.TOOL_SPECIFIC_SEO[slug]
        faqs = extract_faqs_from_html(seo_html)
        if not faqs:
            faqs = [
                (f"Is this {original_title} free to use?", "Yes, it is 100% free with no hidden charges or limits."),
                ("Are my files or data uploaded to a server?", "No. All processing happens locally in your browser to ensure complete privacy."),
                ("Does this tool work on mobile devices?", "Yes, our tool is fully responsive and works perfectly on mobile phones, tablets, and desktop computers.")
            ]
        return {
            'title': f"{original_title} Online - Fast, Free & Secure | MultiTools Hub",
            'description': f"Use {original_title} online for free. Fast, secure, and client-side processing for ultimate privacy. Instantly format, convert, and process tasks.",
            'html': seo_html,
            'faqs': faqs
        }
        
    raise ValueError(f"Tool {slug} not found in any database!")

def update_youtube_tool_interactive():
    filepath = os.path.join('tools', 'web', 'youtube-video-downloader.html')
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()
        
    # Update title in header
    html = re.sub(r'<h1[^>]*>.*?</h1>', '<h1 style="font-size: 3.5rem; margin-bottom: 20px; background: linear-gradient(135deg, var(--text-main), var(--primary)); -webkit-background-clip: text; background-clip: text; -webkit-text-fill-color: transparent;">YouTube Video Metadata & SEO Inspector</h1>', html, flags=re.I)
    
    # Update subtitle
    html = re.sub(r'<p style="color: var\(--text-muted\); font-size: 1.2rem; max-width: 800px; margin-bottom: 40px;">.*?</p>', '<p style="color: var(--text-muted); font-size: 1.2rem; max-width: 800px; margin-bottom: 40px;">Inspect YouTube video metadata, title character counts, descriptions, HD thumbnail previews, and responsive embed codes online for creator SEO.</p>', html, flags=re.I)
    
    # Update button label
    html = html.replace('Process Youtube Video Downloader', 'Inspect Video Metadata')
    
    # Update input label & desc
    html = html.replace('Paste the link of the YouTube video you wish to download (supports Shorts, standard, and mobile share links).', 'Paste the link of any YouTube video or Short to inspect metadata, title length, HD thumbnail graphics, and responsive embed code.')
    
    # Replace the script block with functional YouTube inspector script
    working_js = """
<script>
    document.addEventListener('DOMContentLoaded', () => {
        const processBtn = document.getElementById('processBtn');
        const urlInput = document.getElementById('youtubeUrl');
        const outputDiv = document.getElementById('toolOutput');
        const imageResultContainer = document.getElementById('imageResultContainer');
        const imageOutput = document.getElementById('imageOutput');

        const extractVideoId = (url) => {
            const regExp = /^.*(youtu.be\/|v\/|u\/\w\/|embed\/|watch\?v=|&v=|\/shorts\/)([^#&?]*).*/;
            const match = url.trim().match(regExp);
            return (match && match[2].length === 11) ? match[2] : null;
        };

        if (processBtn && urlInput) {
            processBtn.addEventListener('click', async () => {
                const url = urlInput.value.trim();
                if (!url) {
                    outputDiv.innerHTML = '<span style="color:#ef4444;">Please enter a valid YouTube video URL.</span>';
                    return;
                }

                const videoId = extractVideoId(url);
                if (!videoId) {
                    outputDiv.innerHTML = '<span style="color:#ef4444;">Could not parse a valid YouTube Video ID. Please verify the URL format.</span>';
                    return;
                }

                outputDiv.innerHTML = '<span style="color:var(--primary);">Fetching public video metadata...</span>';

                try {
                    const oembedUrl = `https://noembed.com/embed?url=https://www.youtube.com/watch?v=${videoId}`;
                    const response = await fetch(oembedUrl);
                    const data = await response.json();

                    const title = data.title || "YouTube Video";
                    const author = data.author_name || "Unknown Channel";
                    const authorUrl = data.author_url || "#";
                    const maxResThumb = `https://img.youtube.com/vi/${videoId}/maxresdefault.jpg`;
                    const hqThumb = `https://img.youtube.com/vi/${videoId}/hqdefault.jpg`;
                    const embedCode = `<iframe width="560" height="315" src="https://www.youtube-nocookie.com/embed/${videoId}" title="${title.replace(/"/g, '&quot;')}" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>`;

                    let reportHtml = `
<strong>Video Title:</strong> ${title}
<strong>Channel:</strong> <a href="${authorUrl}" target="_blank" rel="noopener noreferrer" style="color:var(--primary); text-decoration:underline;">${author}</a>
<strong>Video ID:</strong> <code>${videoId}</code>
<strong>Title Length:</strong> ${title.length} characters (${title.length <= 60 ? '<span style="color:#10b981;">Optimal for Search</span>' : '<span style="color:#f59e0b;">May truncate on mobile (>60 chars)</span>'})

<strong>Thumbnails:</strong>
- <a href="${maxResThumb}" target="_blank" rel="noopener noreferrer" style="color:var(--primary);">Download 1080p MaxRes Thumbnail</a>
- <a href="${hqThumb}" target="_blank" rel="noopener noreferrer" style="color:var(--primary);">Download High-Quality (HQ) Thumbnail</a>

<strong>Responsive HTML Embed Code:</strong>
<pre style="background:rgba(255,255,255,0.05); padding:10px; border-radius:8px; overflow-x:auto;">${embedCode.replace(/</g, '&lt;').replace(/>/g, '&gt;')}</pre>
                    `;

                    outputDiv.innerHTML = reportHtml;

                    if (imageResultContainer && imageOutput) {
                        imageOutput.src = maxResThumb;
                        imageOutput.onerror = () => { imageOutput.src = hqThumb; };
                        imageResultContainer.style.display = 'block';
                    }

                } catch (e) {
                    const maxResThumb = `https://img.youtube.com/vi/${videoId}/maxresdefault.jpg`;
                    outputDiv.innerHTML = `
<strong>Video ID Detected:</strong> <code>${videoId}</code>
<strong>Direct Thumbnail Link:</strong> <a href="${maxResThumb}" target="_blank" rel="noopener noreferrer" style="color:var(--primary);">Open High-Res Thumbnail</a>
<strong>Embed Link:</strong> <code>https://www.youtube-nocookie.com/embed/${videoId}</code>
                    `;
                }
            });
        }
    });
</script>
"""
    if 'extractVideoId' not in html:
        html = html.replace('</body>', f'{working_js}\n</body>')

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Updated youtube-video-downloader.html interactive logic.")

def update_tool_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        html = f.read()

    # Determine cat and slug
    parts = filepath.replace('\\', '/').split('/')
    cat = parts[-2]
    slug = parts[-1].replace('.html', '')

    # Extract original H1 tool name
    h1_match = re.search(r'<h1[^>]*>(.*?)</h1>', html, re.I | re.DOTALL)
    tool_name = re.sub(r'<[^>]+>', '', h1_match.group(1)).strip() if h1_match else slug.replace('-', ' ').title()
    
    # Get rich data
    tool_data = get_tool_data(cat, slug, tool_name)
    
    # 1. Update Title
    html = re.sub(r'<title>.*?</title>', f'<title>{tool_data["title"]}</title>', html, flags=re.I)
    
    # 2. Update Meta Description
    if '<meta name="description"' in html:
        html = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{tool_data["description"]}">', html, flags=re.I)
    else:
        html = re.sub(r'(</head>)', f'    <meta name="description" content="{tool_data["description"]}">\n\\1', html, flags=re.I)

    # 3. Canonical URL
    canonical_url = f"https://www.multitoolshub.co.in/tools/{cat}/{slug}.html"
    if '<link rel="canonical"' in html:
        html = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{canonical_url}">', html, flags=re.I)
    else:
        html = re.sub(r'(</head>)', f'    <link rel="canonical" href="{canonical_url}">\n\\1', html, flags=re.I)

    # 4. Clean ad slot placeholder text
    html = html.replace('<div style="color:var(--text-muted); font-size:0.7rem;">Top Advertisement Slot</div>', '')
    html = html.replace('<div style="color:var(--text-muted); font-size:0.7rem;">In-Content Advertisement Slot</div>', '')
    html = html.replace('<div style="color:var(--text-muted); font-size:0.7rem;">Footer Advertisement Slot</div>', '')

    # 5. Remove existing schemas
    html = re.sub(r'<script type="application/ld\+json">.*?</script>', '', html, flags=re.DOTALL | re.I)

    # 6. Build combined Structured Data (FAQPage, WebApplication, BreadcrumbList)
    cat_display_name = CATEGORY_NAMES.get(cat, cat.title())
    
    faq_schema = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {
                "@type": "Question",
                "name": q,
                "acceptedAnswer": {
                    "@type": "Answer",
                    "text": a
                }
            } for q, a in tool_data['faqs']
        ]
    }
    
    web_app_schema = {
        "@context": "https://schema.org",
        "@type": "WebApplication",
        "name": tool_name,
        "url": canonical_url,
        "applicationCategory": "UtilitiesApplication",
        "operatingSystem": "All",
        "browserRequirements": "Requires HTML5, CSS3, and JavaScript",
        "offers": {
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "USD"
        },
        "creator": {
            "@type": "Organization",
            "name": "MultiTools Hub",
            "url": "https://www.multitoolshub.co.in"
        }
    }
    
    breadcrumb_schema = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": 1,
                "name": "Home",
                "item": "https://www.multitoolshub.co.in/"
            },
            {
                "@type": "ListItem",
                "position": 2,
                "name": cat_display_name,
                "item": f"https://www.multitoolshub.co.in/tools/{cat}/"
            },
            {
                "@type": "ListItem",
                "position": 3,
                "name": tool_name,
                "item": canonical_url
            }
        ]
    }

    schemas_code = f"""
    <script type="application/ld+json">
{json.dumps(faq_schema, indent=4)}
    </script>
    <script type="application/ld+json">
{json.dumps(web_app_schema, indent=4)}
    </script>
    <script type="application/ld+json">
{json.dumps(breadcrumb_schema, indent=4)}
    </script>
"""
    # Insert schemas before </head>
    html = re.sub(r'(</head>)', lambda m: f'{schemas_code}{m.group(1)}', html, flags=re.I)

    # 7. Replace the old generic section with the rich HTML guide
    new_section = f"""<section class="tool-content-guide" style="margin-top: 60px; background: transparent; border: none; box-shadow: none;">
{tool_data['html'].strip()}
    </section>"""

    # Look for existing tool-content-guide or seo-content
    if '<section class="tool-content-guide"' in html:
        html = re.sub(r'<section class="tool-content-guide"[^>]*>.*?</section>', lambda m: new_section, html, flags=re.DOTALL | re.I)
    elif '<section class="seo-content' in html:
        html = re.sub(r'<section class="seo-content[^>]*>.*?</section>', lambda m: new_section, html, flags=re.DOTALL | re.I)
    else:
        # Fallback insert before bottom ad or main end
        if 'id="ad-bottom"' in html:
            html = re.sub(r'(<div class="adsense-slot ads-bottom")', lambda m: f'{new_section}\n\n        {m.group(1)}', html, flags=re.I)
        else:
            html = re.sub(r'(</main>)', lambda m: f'{new_section}\n    {m.group(1)}', html, flags=re.I)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(html)

def update_all_tools():
    tool_files = []
    for r, d, fs in os.walk('tools'):
        for f in fs:
            if f.endswith('.html') and f != 'index.html':
                tool_files.append(os.path.join(r, f))

    print(f"Updating all {len(tool_files)} tool pages with rich unique content...")
    success = 0
    errors = 0
    for tf in tool_files:
        try:
            update_tool_file(tf)
            success += 1
        except Exception as e:
            print(f"Error updating {tf}: {e}")
            errors += 1

    print(f"Completed: {success} successfully updated, {errors} errors.")

def update_site_links_and_sitemaps():
    print("Updating index.html, sitemap.html, and sitemap.xml...")
    # Update index.html
    with open('index.html', 'r', encoding='utf-8') as f:
        idx = f.read()
    idx = idx.replace('Youtube Video Downloader', 'YouTube Metadata & SEO Inspector')
    idx = idx.replace('Download Youtube videos in high quality with our fast and secure tool.', 'Inspect YouTube video titles, tags, HD thumbnails, and responsive embed codes.')
    idx = idx.replace('<div style="color:var(--text-muted); font-size:0.7rem;">Top Advertisement Slot</div>', '')
    idx = idx.replace('<div style="color:var(--text-muted); font-size:0.7rem;">Footer Advertisement Slot</div>', '')
    with open('index.html', 'w', encoding='utf-8') as f:
        f.write(idx)
        
    # Update sitemap.html
    if os.path.exists('sitemap.html'):
        with open('sitemap.html', 'r', encoding='utf-8') as f:
            sm = f.read()
        sm = sm.replace('Youtube Video Downloader', 'YouTube Metadata & SEO Inspector')
        with open('sitemap.html', 'w', encoding='utf-8') as f:
            f.write(sm)

    # Update sitemap.xml
    if os.path.exists('generate_sitemap.py'):
        print("Regenerating sitemap.xml...")
        import subprocess
        subprocess.run(['python', 'generate_sitemap.py'], check=False)

if __name__ == '__main__':
    update_youtube_tool_interactive()
    update_all_tools()
    update_site_links_and_sitemaps()
