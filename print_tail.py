from pathlib import Path
p = Path(r"C:\Users\Akshat jain\OneDrive\Desktop\index-tts\webui.py")
s = p.read_text(encoding='utf-8')
print('--- file length:', len(s))
print('--- tail 400 chars (repr) ---')
print(repr(s[-400:]))
