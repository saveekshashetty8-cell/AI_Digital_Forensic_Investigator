
function switchTab(tabId, btn) {
  document.querySelectorAll('.tab-panel').forEach(p => p.classList.remove('active'));
  document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
  document.getElementById(tabId).classList.add('active');
  btn.classList.add('active');
}

function selectLanguage(lang, btn) {
  document.querySelectorAll('.lang-btn').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  const box = document.getElementById('explanation-text');
  if (box && window.EXPLANATIONS) {
    box.textContent = window.EXPLANATIONS[lang] || window.EXPLANATIONS['en'];
    box.dataset.lang = lang;
  }
}

async function readAloud() {
  const box = document.getElementById('explanation-text');
  if (!box) return;
  const text = box.textContent.trim();
  const lang = box.dataset.lang || 'en';
  const status = document.getElementById('tts-status');
  if (status) status.textContent = 'Generating voice...';

  try {
    const resp = await fetch('/api/tts', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text, lang })
    });
    if (resp.ok) {
      const blob = await resp.blob();
      const url = URL.createObjectURL(blob);
      const audio = document.getElementById('tts-audio');
      audio.src = url;
      audio.style.display = 'block';
      audio.play();
      if (status) {
        status.textContent = lang === 'tcy'
          ? 'Playing audio explanation (using Kannada voice fallback for Tulu).'
          : 'Playing audio explanation.';
      }
      return;
    }
  } catch (err) {
    console.warn('gTTS failed, using browser SpeechSynthesis:', err);
  }

  if ('speechSynthesis' in window) {
    const utter = new SpeechSynthesisUtterance(text);
    const map = { en: 'en-IN', kn: 'kn-IN', ta: 'ta-IN', te: 'te-IN', hi: 'hi-IN', tcy: 'kn-IN' };
    utter.lang = map[lang] || 'en-IN';
    window.speechSynthesis.cancel();
    window.speechSynthesis.speak(utter);
    if (status) status.textContent = 'Reading aloud via browser speech.';
  } else if (status) {
    status.textContent = 'Voice playback unavailable in this browser.';
  }
}
