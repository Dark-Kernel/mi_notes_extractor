import os
import re
import html
from pathlib import Path
from difflib import SequenceMatcher

# path to base extraction dir
base = Path("notes_extracted")
images_dir = base / "images"
images_dir.mkdir(exist_ok=True)

# collect available image filenames
image_files = [f.name for f in images_dir.iterdir() if f.is_file()]

def closest_image_match(token):
    best_match = None
    best_ratio = 0.0
    for img in image_files:
        ratio = SequenceMatcher(None, token, img).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_match = img
    return best_match if best_ratio > 0.75 else None

# def link_images_in_text(text):
#     # match likely image hashes (length >= 32 hex chars)
#     for m in re.findall(r'\b[a-f0-9]{32,}\b', text):
#         match = closest_image_match(m)
#         if match:
#             rel_path = f"./images/{match}"
#             text = text.replace(m, f"![image]({rel_path})")
#     return text

def link_images_in_text(text):
    # match 32–40 lowercase hex strings bounded by word boundaries
    pattern = re.compile(r'\b[a-f0-9]{32,40}\b')

    def repl(m):
        token = m.group(0)
        match = closest_image_match(token)
        if not match:
            return token
        # ensure extension present
        if not match.lower().endswith(('.jpg', '.jpeg', '.png', '.mp3')):
            match += '.jpeg'
        return f"![image](images/{match})"

    # replace all tokens exactly once
    return pattern.sub(repl, text)


def clean_text(t):
    t = html.unescape(t)
    t = re.sub(r'\\[nrt]', lambda m: {'\\n': '\n', '\\r': '', '\\t': '    '}[m.group()], t)
    t = re.sub(r'\bB[A-Z0-9]{0,3}', '', t)
    t = re.sub(r'\b2["\-_=\[\]A-Za-z0-9]{0,3}', '', t)
    t = re.sub(r'(z|\(|J\w?|<0/></>)$', '', t.strip(), flags=re.M)
    t = re.sub(r'<\/?u>|<br\s*\/?>|<\/?[^>]+>', '', t)
    t = re.sub(r'&nbsp;?', ' ', t)
    t = re.sub(r'\s+\n', '\n', t)
    t = re.sub(r'\n{2,}', '\n\n', t)
    return t.strip()

def remove_duplicates(body):
    parts = [p.strip() for p in body.split('common') if p.strip()]
    uniq = []
    for p in parts:
        if p not in uniq:
            uniq.append(p)
    return '\n\n---\n\n'.join(uniq)

def safe_filename(name, content):
    if not name.strip():
        name = content.strip().split('\n')[0][:40]
    name = re.sub(r'[^a-zA-Z0-9_-]+', '_', name.strip())
    return (name or "untitled") + ".md"

import json
with open("notess.json", "r", encoding="utf-8") as f:
    notes = json.load(f)

for n in notes:
    folder = clean_text(n.get("folder", "Misc"))
    title = clean_text(n.get("title", ""))
    body = clean_text(n.get("body", ""))
    body = link_images_in_text(body)

    folder_path = base / folder
    folder_path.mkdir(parents=True, exist_ok=True)

    filename = safe_filename(title, body)
    file_path = folder_path / filename

    with open(file_path, "w", encoding="utf-8") as f:
        if title:
            f.write(f"# {title}\n\n")
        f.write(body + "\n")

print("Notes exported and image references linked.")

