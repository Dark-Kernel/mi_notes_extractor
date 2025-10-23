strings apps/com.miui.notes/miui_bak/_tmp_bak > test.txt
python miui_notes_extractor.py
python chunks_to_json.py
python notes_cleaner.py
cp -r apps/com.miui.notes/miui_att notes_extracted/images
find notes_extracted/images -type f ! -name "*.mp3" ! -name "*.jpeg" | sed 's/^\(.*\)$/mv "\1" "\1.jpeg"/' | bash
