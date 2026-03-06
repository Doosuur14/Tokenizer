import os
import re
from bs4 import BeautifulSoup


STOPWORDS = {
    "i", "me", "my", "myself", "we", "our", "ours", "ourselves",
    "you", "your", "yours", "yourself", "yourselves",
    "he", "him", "his", "himself", "she", "her", "hers", "herself",
    "it", "its", "itself", "they", "them", "their", "theirs", "themselves",
    "what", "which", "who", "whom", "this", "that", "these", "those",
    "am", "is", "are", "was", "were", "be", "been", "being",
    "have", "has", "had", "having", "do", "does", "did", "doing",
    "a", "an", "the", "and", "but", "if", "or", "because", "as",
    "until", "while", "of", "at", "by", "for", "with", "about",
    "against", "between", "into", "through", "during", "before",
    "after", "above", "below", "to", "from", "up", "down", "in",
    "out", "on", "off", "over", "under", "again", "further", "then",
    "once", "here", "there", "when", "where", "why", "how", "all",
    "any", "both", "each", "few", "more", "most", "other", "some",
    "such", "no", "nor", "not", "only", "own", "same", "so", "than",
    "too", "very", "s", "t", "can", "will", "just", "don", "should",
    "now"
}

folder = "text-files"  
all_tokens = set()
lemma_dict = {}


noise_pattern = re.compile(r'\d')

for filename in os.listdir(folder):
    if not filename.endswith((".html", ".txt")):
        continue
    filepath = os.path.join(folder, filename)
    with open(filepath, "r", encoding="utf-8") as f:
        html = f.read()
    soup = BeautifulSoup(html, "html.parser")
    text = soup.get_text()
    words = re.findall(r'\b[a-zA-Z]+\b', text)  

    for word in words:
        word = word.lower()
        if word in STOPWORDS or noise_pattern.search(word):
            continue
        all_tokens.add(word)
        lemma = word.rstrip("s") 
        if lemma not in lemma_dict:
            lemma_dict[lemma] = []
        lemma_dict[lemma].append(word)


with open("tokens.txt", "w", encoding="utf-8") as f:
    for token in sorted(all_tokens):
        f.write(token + "\n")


with open("lemmatized_tokens.txt", "w", encoding="utf-8") as f:
    for lemma, tokens in sorted(lemma_dict.items()):
        line = lemma + " " + " ".join(sorted(set(tokens)))
        f.write(line + "\n")

print("Tokenization and lemmatization complete!")