import os
import re

def analyze_tools():
    print("=== ANALYZING TOOLS ===")
    tool_files = []
    for r, d, fs in os.walk('tools'):
        for f in fs:
            if f.endswith('.html') and f != 'index.html':
                tool_files.append(os.path.join(r, f))
    
    print(f"Total tools found: {len(tool_files)}")
    
    policy_issues = []
    broken_tools = []
    thin_content = []
    missing_faqs = []
    
    for tf in tool_files:
        with open(tf, 'r', encoding='utf-8') as f:
            html = f.read()
        
        # Policy checks
        lower_tf = tf.lower()
        if 'youtube' in lower_tf and 'download' in lower_tf:
            policy_issues.append((tf, "YouTube video downloader violates AdSense Copyright & Terms"))
            
        # Check for generic boilerplate
        is_boilerplate = "is a specialized, professional-grade online utility designed to simplify your workflow" in html
        
        # Check text length inside tool-content-guide or seo-content
        guide_match = re.search(r'<section class=[\'"](tool-content-guide|seo-content)[\'"][^>]*>(.*?)</section>', html, re.DOTALL | re.IGNORECASE)
        guide_text = ""
        if guide_match:
            guide_text = re.sub(r'<[^>]+>', ' ', guide_match.group(2))
            guide_text = re.sub(r'\s+', ' ', guide_text).strip()
            
        words = len(guide_text.split())
        
        if words < 250 or is_boilerplate:
            thin_content.append((tf, words, is_boilerplate))
            
        # Check script functionality: Does it have processBtn and script handling it?
        if 'id="processBtn"' in html or 'id=\'processBtn\'' in html:
            if 'addEventListener' not in html and 'onclick' not in html and 'processBtn.onclick' not in html:
                broken_tools.append((tf, "Has processBtn but no click handler!"))
                
        if 'FAQPage' not in html:
            missing_faqs.append(tf)

    print(f"\n1. Policy issues found: {len(policy_issues)}")
    for p in policy_issues:
        print("   -", p[0], "-->", p[1])
        
    print(f"\n2. Tools with thin / generic boilerplate content: {len(thin_content)} / {len(tool_files)}")
    print(f"\n3. Tools with non-functional / missing button handlers: {len(broken_tools)}")
    for b in broken_tools:
        print("   -", b[0], "-->", b[1])
        
    print(f"\n4. Tools missing FAQPage schema: {len(missing_faqs)}")

def analyze_blogs():
    print("\n=== ANALYZING BLOGS ===")
    blog_dir = 'blog'
    blog_files = [f for f in os.listdir(blog_dir) if f.endswith('.html') and f != 'index.html']
    print(f"Total blog posts: {len(blog_files)}")
    
    broken_images = []
    short_posts = []
    no_schema = []
    
    for bf in blog_files:
        path = os.path.join(blog_dir, bf)
        with open(path, 'r', encoding='utf-8') as f:
            html = f.read()
            
        # Check images
        imgs = re.findall(r'<img[^>]+src=[\'\"]([^\'\"]+)[\'\"]', html)
        for src in imgs:
            if src.startswith('../'):
                local_path = src[3:]
                if not os.path.exists(local_path):
                    broken_images.append((bf, src))
            elif not src.startswith(('http://', 'https://', 'data:')):
                local_path = os.path.join(blog_dir, src)
                if not os.path.exists(local_path):
                    broken_images.append((bf, src))
                    
        # Word count
        text = re.sub(r'<script.*?</script>', '', html, flags=re.DOTALL | re.IGNORECASE)
        text = re.sub(r'<style.*?</style>', '', text, flags=re.DOTALL | re.IGNORECASE)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'\s+', ' ', text).strip()
        w_count = len(text.split())
        if w_count < 500:
            short_posts.append((bf, w_count))
            
        if 'BlogPosting' not in html and 'Article' not in html:
            no_schema.append(bf)
            
    print(f"\n1. Broken image references in blogs: {len(broken_images)}")
    for bi in broken_images[:10]:
        print("   - In", bi[0], "missing:", bi[1])
    print(f"\n2. Short posts (< 500 words total): {len(short_posts)}")
    print(f"\n3. Posts missing Article/BlogPosting Schema: {len(no_schema)} / {len(blog_files)}")

def analyze_trust_pages():
    print("\n=== ANALYZING TRUST & COMPLIANCE PAGES ===")
    pages = ['about.html', 'contact.html', 'privacy.html', 'terms.html', 'disclaimer.html', 'ads.txt', 'robots.txt']
    for p in pages:
        if os.path.exists(p):
            with open(p, 'r', encoding='utf-8') as f:
                content = f.read()
            print(f"- {p}: Exists ({len(content)} chars)")
            if p == 'ads.txt':
                print(f"  Content: {content.strip()}")
            placeholders = re.findall(r'(\[email protected\]|example\.com|your-email|TODO|placeholder)', content, re.IGNORECASE)
            if placeholders:
                print(f"  WARNING: Placeholders detected: {set(placeholders)}")
        else:
            print(f"- {p}: MISSING!")

if __name__ == '__main__':
    analyze_tools()
    analyze_blogs()
    analyze_trust_pages()
