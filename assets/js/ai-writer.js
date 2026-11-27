/**
 * MultiTools Hub - AI Content Writer Engine
 * Keyless Pollinations AI Integration with Optional Google Gemini API Key Override
 * Plain text output with automatic Markdown stripping (no **, ###, ####, etc.)
 */

/**
 * Strip raw markdown formatting (headings, asterisks, bold/italics, quotes, code blocks, links)
 * to ensure pure clean plain text for copying, viewing, and downloading.
 */
function stripMarkdown(text) {
    if (!text || typeof text !== 'string') return '';

    return text
        // Remove code block markers but keep inner code
        .replace(/```[^\n]*\n([\s\S]*?)\n```/g, '$1')
        .replace(/```([\s\S]*?)```/g, '$1')
        .replace(/`([^`\n]+)`/g, '$1')
        // Convert asterisk or plus list bullets (* item) to clean hyphen bullets (- item)
        .replace(/^[ \t]*[*+]\s+/gm, '- ')
        // Remove markdown heading hashes (#, ##, ###, ####, etc.) at line start
        .replace(/^#{1,6}\s+/gm, '')
        // Remove blockquote symbol (> text) at line start
        .replace(/^>\s+/gm, '')
        // Remove bold & italic markdown combinations (***text***, **text**, *text*, ___text___, __text__, _text_)
        .replace(/\*\*\*([^*]+)\*\*\*/g, '$1')
        .replace(/\*\*([^*]+)\*\*/g, '$1')
        .replace(/\*([^*\n]+)\*/g, '$1')
        .replace(/___([^_]+)___/g, '$1')
        .replace(/__([^_]+)__/g, '$1')
        .replace(/_([^_\n]+)_/g, '$1')
        // Remove strikethrough (~~text~~)
        .replace(/~~([^~]+)~~/g, '$1')
        // Remove markdown images: ![alt](url) -> alt
        .replace(/!\[([^\]]*)\]\([^)]+\)/g, '$1')
        // Remove markdown links: [text](url) -> text
        .replace(/\[([^\]]+)\]\([^)]+\)/g, '$1')
        // Remove horizontal rules (---, ***, ___)
        .replace(/^[ \t]*[-*_]{3,}[ \t]*$/gm, '')
        // Clean any leftover standalone or trailing markdown symbols
        .replace(/^#{1,6}\s*/gm, '')
        .replace(/\*{2,}/g, '')
        // Clean stray markdown asterisks around words
        .replace(/(^|\s)\*(?=\S)/g, '$1')
        .replace(/(?<=\S)\*($|\s|[.,!?;:])/g, '$1')
        // Normalize multiple consecutive blank lines to at most two
        .replace(/\n{3,}/g, '\n\n')
        .trim();
}

if (typeof window !== 'undefined') {
    window.stripMarkdown = stripMarkdown;
}

if (typeof document !== 'undefined') {
    document.addEventListener('DOMContentLoaded', () => {
    const inputTopic = document.getElementById('aiTopic');
    const outputBox = document.getElementById('aiOutput');
    const wordCountEl = document.getElementById('wordCount');
    const charCountEl = document.getElementById('charCount');
    const generateBtn = document.getElementById('btnGenerate');
    const apiKeyInput = document.getElementById('geminiApiKey');
    const toggleApiKeyBtn = document.getElementById('toggleApiKey');

    if (!inputTopic || !outputBox || !generateBtn) return;

    // Load API Key from localStorage
    if (apiKeyInput) {
        apiKeyInput.value = localStorage.getItem('gemini_api_key') || '';
        apiKeyInput.addEventListener('input', () => {
            localStorage.setItem('gemini_api_key', apiKeyInput.value.trim());
        });
    }

    // Toggle API Key visibility
    if (toggleApiKeyBtn && apiKeyInput) {
        toggleApiKeyBtn.addEventListener('click', () => {
            const isPassword = apiKeyInput.type === 'password';
            apiKeyInput.type = isPassword ? 'text' : 'password';
            toggleApiKeyBtn.innerHTML = isPassword ? '<i class="far fa-eye-slash"></i>' : '<i class="far fa-eye"></i>';
        });
    }

    // Live Word/Char Count
    outputBox.addEventListener('input', updateStats);

    function updateStats() {
        const text = outputBox.value || '';
        const chars = text.length;
        const words = text.trim() === '' ? 0 : text.trim().split(/\s+/).length;
        if (wordCountEl) wordCountEl.innerText = `Words: ${words}`;
        if (charCountEl) charCountEl.innerText = `Characters: ${chars}`;
    }

    // Generate Button Click
    generateBtn.addEventListener('click', async () => {
        const topic = inputTopic.value.trim();
        if (!topic) {
            alert('Please enter a topic or prompt first!');
            inputTopic.focus();
            return;
        }

        const type = document.getElementById('aiType') ? document.getElementById('aiType').value : 'blog';
        const tone = document.getElementById('aiTone') ? document.getElementById('aiTone').value : 'professional';
        const length = document.getElementById('aiLength') ? document.getElementById('aiLength').value : 'medium';
        const lang = document.getElementById('aiLang') ? document.getElementById('aiLang').value : 'english';

        // Visual loading state
        const originalText = generateBtn.innerHTML;
        generateBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Generating Content...';
        generateBtn.disabled = true;
        outputBox.value = "AI is thinking...\nConnecting to AI engine...\nDrafting clean plain-text content...";
        updateStats();

        const wordTarget = length === 'short' ? '150' : length === 'long' ? '600' : '300';
        const prompt = `Act as an expert AI Content Writer. Write a high-quality, original, and engaging ${type} about: "${topic}".
Tone: ${tone}.
Target Length: approximately ${wordTarget} words.
Language: Write the entire output in ${lang}.

STRICT PLAIN TEXT FORMATTING RULES:
- Output 100% clean plain text ONLY.
- DO NOT use any markdown symbols: no asterisks (like **bold** or *italic*), no heading hashes (like #, ##, ###, ####), no underscores, no backticks, and no blockquotes (>).
- Format headings as clear, standalone uppercase or title-case lines followed by a blank line.
- For lists, use simple numbers (1., 2.) or simple hyphens (-).
- Do not output meta commentary, conversational intro, or notes—output only the finished, clean text.`;

        try {
            let generatedText = "";
            const localApiKey = localStorage.getItem('gemini_api_key');

            if (localApiKey) {
                // User provided personal Gemini API key
                outputBox.value = "AI is thinking...\nConnecting to Google Gemini API via custom key...\nSynthesizing output...";
                
                let geminiRes = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash:generateContent?key=${localApiKey}`, {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({
                        contents: [{ parts: [{ text: prompt }] }]
                    })
                });

                // Fallback to gemini-1.5-flash if 2.5 is not available for that key
                if (!geminiRes.ok && geminiRes.status === 404) {
                    geminiRes = await fetch(`https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key=${localApiKey}`, {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({
                            contents: [{ parts: [{ text: prompt }] }]
                        })
                    });
                }

                if (!geminiRes.ok) {
                    const errData = await geminiRes.json().catch(() => ({}));
                    const errMsg = errData.error?.message || `API error (${geminiRes.status})`;
                    throw new Error(`Custom Gemini API Key error: ${errMsg}. Please verify your key under 'Custom API Key' or remove it to use the built-in free AI.`);
                }

                const data = await geminiRes.json();
                generatedText = data.candidates?.[0]?.content?.parts?.[0]?.text;
            } else {
                // Default: Free, keyless Pollinations AI engine
                outputBox.value = "AI is thinking...\nConnecting to free Pollinations AI engine...\nCrafting content...";

                const pollinationsUrl = `https://text.pollinations.ai/${encodeURIComponent(prompt)}?model=openai-fast`;
                const response = await fetch(pollinationsUrl);

                if (!response.ok) {
                    if (response.status === 402 || response.status === 429) {
                        throw new Error("The free public AI engine is currently receiving high traffic. Please wait 10-15 seconds and click 'Generate Content' again, or connect your own Gemini key above.");
                    }
                    throw new Error(`AI service returned status ${response.status}. Please try again in a few moments.`);
                }

                generatedText = await response.text();
            }

            if (generatedText && generatedText.trim()) {
                // Post-process to guarantee all markdown symbols (**, ###, ####, etc.) are stripped
                outputBox.value = stripMarkdown(generatedText);
            } else {
                throw new Error("No content was returned. Please try rephrasing your topic.");
            }
            updateStats();
        } catch (error) {
            outputBox.value = `⚠️ Notice: ${error.message}`;
            updateStats();
        } finally {
            generateBtn.innerHTML = originalText;
            generateBtn.disabled = false;
        }
    });
    });
}

// Helper Functions exposed to global scope for HTML inline onclick attributes
if (typeof window !== 'undefined') {
    window.fillPrompt = function(text) {
        const input = document.getElementById('aiTopic');
        if (input) {
            input.value = text;
            input.focus();
        }
    };

    window.copyContent = function() {
    const outputBox = document.getElementById('aiOutput');
    if (!outputBox) return;
    let text = outputBox.value;
    if (!text || text.startsWith('⚠️') || text.startsWith('AI is thinking')) {
        alert('Please generate valid content first before copying.');
        return;
    }

    // Ensure clean plain text without any markdown symbols before copying
    const cleanText = stripMarkdown(text);
    outputBox.value = cleanText;

    navigator.clipboard.writeText(cleanText).then(() => {
        const btn = document.getElementById('copyBtn');
        if (btn) {
            const originalHTML = btn.innerHTML;
            btn.innerHTML = '<i class="fas fa-check"></i> Copied Clean Text!';
            setTimeout(() => {
                btn.innerHTML = originalHTML;
            }, 2000);
        }
    }).catch(() => {
        alert('Failed to copy text. Please select and copy manually.');
    });
};

window.clearContent = function() {
    const outputBox = document.getElementById('aiOutput');
    if (outputBox) outputBox.value = '';
    const wordCountEl = document.getElementById('wordCount');
    const charCountEl = document.getElementById('charCount');
    if (wordCountEl) wordCountEl.innerText = 'Words: 0';
    if (charCountEl) charCountEl.innerText = 'Characters: 0';
};

window.downloadContent = function() {
    const outputBox = document.getElementById('aiOutput');
    if (!outputBox) return;
    let text = outputBox.value;
    if (!text || text.startsWith('⚠️') || text.startsWith('AI is thinking')) {
        alert('Nothing to download! Please generate valid content first.');
        return;
    }

    // Ensure clean plain text without any markdown symbols before downloading
    const cleanText = stripMarkdown(text);
    outputBox.value = cleanText;

    const blob = new Blob([cleanText], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `ai-content-${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
    };
}
