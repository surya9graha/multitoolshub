/**
 * MultiTools Hub - Google AdSense Integration
 * Production-ready AdSense management script
 */

const ADSENSE_CLIENT_ID = "ca-pub-1356057643477835";
const ADSENSE_SCRIPT_URL = "https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js";

function initAds() {
    // 1. Ensure the official AdSense client library is present
    if (!document.querySelector(`script[src*='adsbygoogle.js']`)) {
        const script = document.createElement('script');
        script.async = true;
        script.src = `${ADSENSE_SCRIPT_URL}?client=${ADSENSE_CLIENT_ID}`;
        script.crossOrigin = "anonymous";
        document.head.appendChild(script);
    }

    // 2. Only push ads if legitimate slots with real IDs are present
    const slots = document.querySelectorAll('.adsense-slot[data-ad-slot]');
    if (!slots.length) return;

    slots.forEach(slot => {
        const slotId = slot.getAttribute('data-ad-slot');
        // Avoid dummy/placeholder slot IDs
        if (!slotId || slotId.startsWith('000000000')) return;

        try {
            (window.adsbygoogle = window.adsbygoogle || []).push({});
        } catch (e) {
            console.debug("AdSense status:", e);
        }
    });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => setTimeout(initAds, 500));
} else {
    setTimeout(initAds, 500);
}
