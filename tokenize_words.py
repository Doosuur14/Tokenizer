import os
import re
import ssl
from bs4 import BeautifulSoup  # pip install beautifulsoup4
import nltk
from nltk.stem import WordNetLemmatizer

# Fix SSL certificate issue on macOS
try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# Download NLTK resources
nltk.download('wordnet')
nltk.download('omw-1.4')

# Folders
PAGES_FOLDER = "pages"         # where your HTML pages are
OUTPUT_FOLDER = "text-files"   # where token and lemma files will be saved
os.makedirs(OUTPUT_FOLDER, exist_ok=True)

lemmatizer = WordNetLemmatizer()

# Process each page
for filename in os.listdir(PAGES_FOLDER):
    page_path = os.path.join(PAGES_FOLDER, filename)
    if not os.path.isfile(page_path):
        continue

    with open(page_path, "r", encoding="utf-8", errors="ignore") as f:
        html = f.read()

    # Remove HTML tags
    text = BeautifulSoup(html, "html.parser").get_text()
    text = text.lower()

    # Extract tokens (words only)
    tokens = re.findall(r"[a-z]+", text)

    # Save tokens
    tokens_file = os.path.join(OUTPUT_FOLDER, f"tokens_{filename}.txt")
    with open(tokens_file, "w", encoding="utf-8") as f:
        for t in tokens:
            f.write(t + "\n")

    # Lemmatize tokens and group by lemma
    lemma_map = {}
    for t in tokens:
        lemma = lemmatizer.lemmatize(t)
        lemma_map.setdefault(lemma, []).append(t)

    # Save lemmas
    lemmas_file = os.path.join(OUTPUT_FOLDER, f"lemmas_{filename}.txt")
    with open(lemmas_file, "w", encoding="utf-8") as f:
        for lemma, words_list in lemma_map.items():
            f.write(lemma + " " + " ".join(words_list) + "\n")

print("✅ Tokenization and lemmatization complete!")