from pathlib import Path
p = Path(r"C:\Users\Akshat jain\OneDrive\Desktop\index-tts\webui.py")
s = p.read_text(encoding='utf-8')
old = 'print(f"🚀 Starting IndexTTS2 on {platform.system()} ({\'CPU\' if not torch.cuda.is_available() else \'GPU\'})")'
new = "print(\"Starting IndexTTS2 on {} ({})\".format(platform.system(), 'CPU' if not torch.cuda.is_available() else 'GPU'))"
if old in s:
    s = s.replace(old, new)
    p.write_text(s, encoding='utf-8')
    print('Replaced emoji startup print with ASCII-safe print')
else:
    print('Target print string not found; aborting')
