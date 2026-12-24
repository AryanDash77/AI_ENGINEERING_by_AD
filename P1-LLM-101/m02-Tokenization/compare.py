import tiktoken

enc = tiktoken.get_encoding("o200k_base")

samples = {
    "English": "The company's profit fell this quarter because costs went up.",
    "Hindi": "लागत बढ़ने के कारण इस तिमाही में कंपनी का मुनाफा घट गया।",
    "Hinglish": "Is quarter mein company ka profit gir gaya because costs badh gayi.",
    "Code": "def add(a, b):\n    return a + b",
    "Numbers": "1250000, 98.6, 3.14159, 2026",
    "Emojis": "Markets are up 🚀📈🎉",
}

for name, text in samples.items():
    words = len(text.split())
    tokens = len(enc.encode(text))
    print(f"{name:10} chars={len(text):3} words={words:2} tokens={tokens:2} per_word={tokens / words:.1f}")
    