/**
 * MultiTools Hub - AI Content Writer Engine
 * Keyless Pollinations AI Integration with Optional Google Gemini API Key Override
 */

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
        outputBox.value = "AI is thinking...\nConnecting to AI engine...\nDrafting content...";
        updateStats();

        const wordTarget = length === 'short' ? '150' : length === 'long' ? '600' : '300';
        const prompt = `Act as an expert AI Content Writer. Write a high-quality, original, and engaging ${type} about: "${topic}".\nTone: ${tone}.\nTarget Length: approximately ${wordTarget} words.\nLanguage: Write the entire output in ${lang}.\nFormat the response cleanly with clear headings and paragraphs. Do not add meta commentary, chat pleasantries, or instructions—output only the finished content.`;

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
                outputBox.value = generatedText.trim();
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

// Helper Functions exposed to global scope for HTML inline onclick attributes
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
    const text = outputBox.value;
    if (!text || text.startsWith('⚠️') || text.startsWith('AI is thinking')) {
        alert('Please generate valid content first before copying.');
        return;
    }

    navigator.clipboard.writeText(text).then(() => {
        const btn = document.getElementById('copyBtn');
        if (btn) {
            const originalHTML = btn.innerHTML;
            btn.innerHTML = '<i class="fas fa-check"></i> Copied!';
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
    const text = outputBox.value;
    if (!text || text.startsWith('⚠️') || text.startsWith('AI is thinking')) {
        alert('Nothing to download! Please generate valid content first.');
        return;
    }
    const blob = new Blob([text], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `ai-content-${Date.now()}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    URL.revokeObjectURL(url);
};
