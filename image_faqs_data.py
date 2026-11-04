# -*- coding: utf-8 -*-
"""
FAQ Data for image tools from image_content.py
"""

IMAGE_FAQS = {
    'image-resizer': [
        ("Will resizing reduce the quality of my image?", "Downsizing images using our bicubic interpolation preserves crisp visual clarity while reducing file size. Upscaling images beyond original dimensions may result in softer pixels."),
        ("How does aspect ratio locking work?", "When aspect ratio is locked, entering a new width automatically computes the mathematically proportional height, preventing visual stretching or squishing."),
        ("Are my private photos uploaded to any server?", "No. The entire resizing process runs inside your local browser memory using HTML5 Canvas; your photos never leave your device.")
    ],
    'image-compressor': [
        ("How does image compression reduce file size without losing quality?", "Lossless and high-grade lossy compression remove redundant metadata, optimize color palettes, and compress repetitive pixel patterns, shedding up to 70% of file size while retaining visual fidelity."),
        ("What image formats are supported for compression?", "Our compressor natively supports JPEG/JPG, PNG, and modern WEBP image formats."),
        ("Is there a file size limit for uploads?", "Because compression occurs in your local browser memory, you can compress files up to 20MB+ smoothly depending on your system RAM.")
    ],
    'jpg-to-png': [
        ("Why should I convert JPG to PNG?", "PNG supports lossless compression and transparent alpha channels, making it ideal for logos, screenshots, diagrams, and digital graphics where sharp lines are critical."),
        ("Will converting JPG to PNG make my image clearer?", "Converting a JPG to PNG stops further generation loss upon resaving, though it cannot restore details already lost during initial JPG compression."),
        ("Does this converter run completely client-side?", "Yes, conversion uses native browser canvas rasterization with zero server dependencies or data transmission.")
    ],
    'png-to-jpg': [
        ("Why convert PNG to JPG?", "PNG files are often 3x to 5x larger than JPGs because of lossless encoding. Converting photographic PNGs to JPG drastically cuts file size for faster website loading."),
        ("What happens to transparent backgrounds when converting to JPG?", "JPEG format does not support transparency. Transparent areas in your PNG are automatically filled with clean white background pixels."),
        ("Can I adjust the JPG output quality?", "Yes, you can configure the JPEG compression quality slider (e.g. 80-90%) for the ideal balance between crisp detail and small file size.")
    ],
    'webp-to-jpg': [
        ("Why convert WEBP to JPG?", "While WEBP is efficient on the web, older image viewers, legacy software, and certain CMS platforms do not natively open or edit WEBP files. Converting to JPG guarantees universal compatibility."),
        ("Does converting WEBP to JPG cause quality loss?", "Our converter applies high-quality JPEG quantization (90%+ quality), retaining virtually identical visual fidelity."),
        ("Can I convert multiple WEBP images at once?", "Yes, you can convert WEBP images rapidly right inside your browser window without uploading files.")
    ],
    'image-flipper': [
        ("What is the difference between flipping and rotating?", "Rotating turns an image around a central axis (e.g. 90 degrees), while flipping produces a mirror reflection across the horizontal or vertical axis."),
        ("Can I flip both horizontally and vertically?", "Yes, you can mirror your photo horizontally (left to right) and vertically (upside down) independently or simultaneously."),
        ("Does flipping alter image resolution?", "No. The canvas transformation flips pixel coordinate matrices while maintaining 100% of original resolution and dimensions.")
    ],
    'blur-image': [
        ("How does the image blur filter work?", "The tool applies a 2D Gaussian blur convolution kernel to pixel clusters, averaging neighboring colors to soften sharp edges and obscure fine details."),
        ("Can I use this tool to censor sensitive information?", "Yes, adjusting the blur radius slider allows you to obscure personal faces, license plates, addresses, and sensitive data before sharing."),
        ("Is the blurred output saved locally?", "Yes, all canvas filtering occurs locally in your device RAM, and the blurred output downloads directly to your device.")
    ],
    'image-watermark': [
        ("How do I add a watermark to my image?", "Type your custom copyright or brand text, adjust font size, opacity, and position (corners or center), and download the watermarked image."),
        ("Can I make the watermark semi-transparent?", "Yes, the opacity slider allows you to create subtle, professional transparent overlays that protect your copyright without obscuring the artwork."),
        ("Does adding a watermark lower image quality?", "No, the watermark is rendered directly on the full-resolution image canvas before exporting.")
    ],
    'meme-generator': [
        ("How do I make a meme using this tool?", "Upload any image or meme template, enter Top Text and Bottom Text, choose font styling, and download your meme instantly."),
        ("What font is used for meme text?", "The generator uses classic Impact and modern sans-serif typography with high-contrast black outlines for maximum readability across all backgrounds."),
        ("Are there watermarks placed on my generated memes?", "No! MultiTools Hub never places watermarks or branding on your generated memes.")
    ],
    'thumbnail-preview': [
        ("How does the YouTube Thumbnail Preview tool work?", "Paste any YouTube video link to instantly inspect the thumbnail in full resolution across desktop, mobile, and search card dimensions."),
        ("What thumbnail resolutions does it show?", "It previews 1080p Full HD (`maxresdefault`), 720p High Quality, and standard mobile preview resolutions."),
        ("Can I download the thumbnail directly?", "Yes, one-click download buttons allow you to save the thumbnail graphic in high definition.")
    ]
}

