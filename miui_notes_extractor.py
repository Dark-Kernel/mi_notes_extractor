import re
import json
with open("test.txt", 'r', encoding='utf-8') as f:
    lines = f.read()


chunks = [c.strip() for c in re.split(r'!vnd\.android\.cursor\.item/text_note', lines) if c.strip()]

folders_known = set([
    "My addmission","Mongo","Java","Important things","Scripts",
    "oxo.st links","Amazing Facts","Quotes + shayari","Create folders"
])

# print(chunks[8], chunks[9].strip())
with open("chunks.txt", 'w', encoding='utf-8') as f:
    f.write('\n\n\n'.join(chunks))
# for line in lines:
#     if(line.strip()=='Scripts`')
#         print(line.strip())


with open("chunks.txt", "r", encoding="utf-8", errors="ignore") as f:
    data = f.read()

# Split by 'common' markers
segments = [seg.strip() for seg in re.split(r'\bcommon\b', data) if seg.strip()]

# Deduplicate repeated note pairs (those that appear consecutively and are nearly identical)
deduped = []
prev = None
for seg in segments:
    cleaned = seg.strip()
    if prev and cleaned.replace('J', '').replace('(', '').strip() == prev.replace('J', '').replace('(', '').strip():
        continue
    deduped.append(cleaned)
    prev = cleaned

# Write separated blocks for manual verification
with open("segmented_notes.txt", "w", encoding="utf-8") as out:
    for block in deduped:
        out.write("-----\n")
        out.write(block.strip() + "\n")

print(f"{len(deduped)} unique segments written to segmented_notes.txt")

#temp_result = {}
#for chunk in chunks:
#    next = chunk.split('common')
#    if(len(next)>1):
#        temp_result[next[0]] = next[1]

#with open("temp_result.txt", 'w', encoding='utf-8') as f:
#    #save as formatter json
#    data = json.dump(temp_result, f)
#    f.write(str(data))
##print(temp_result)

    

