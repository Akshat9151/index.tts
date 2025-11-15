from pathlib import Path
p = Path(r"C:\Users\Akshat jain\OneDrive\Desktop\index-tts\webui.py")
s = p.read_text(encoding='utf-8')
old_seq = '0,0,0,0,0,0,0,0, "", False,  # emo vectors'
if old_seq in s:
    s = s.replace(old_seq, 'v1, v2, v3, v4, v5, v6, v7, v8, emo_text, emo_random,  # emo vectors')
else:
    print('old sequence not found; aborting edit')

# Insert hidden v1..v8 and emo_text/emo_random after the max_mel_tokens slider definition
anchor = 'max_mel_tokens = gr.Slider'
if anchor in s:
    # Find the end of the max_mel_tokens slider block (closing parenthesis on that line)
    # We'll look for the next newline after the line that contains 'max_mel_tokens'
    lines = s.splitlines()
    for i, line in enumerate(lines):
        if 'max_mel_tokens' in line:
            insert_at = i + 1
            break
    else:
        insert_at = None

    if insert_at is not None:
        insertion_lines = [
            '    # per-emotion vector hidden sliders (v1..v8) and hidden text/random',
            '    v1 = gr.Slider(label="emo_v1", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    v2 = gr.Slider(label="emo_v2", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    v3 = gr.Slider(label="emo_v3", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    v4 = gr.Slider(label="emo_v4", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    v5 = gr.Slider(label="emo_v5", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    v6 = gr.Slider(label="emo_v6", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    v7 = gr.Slider(label="emo_v7", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    v8 = gr.Slider(label="emo_v8", minimum=0.0, maximum=1.0, value=0.0, step=0.01, visible=False)',
            '    emo_text = gr.Textbox(label="emo_text", value="", visible=False)',
            '    emo_random = gr.Checkbox(label="emo_random", value=False, visible=False)',
        ]
        # Insert the lines
        lines[insert_at:insert_at] = insertion_lines
        s = '\n'.join(lines)
    else:
        print('Could not find insertion point; aborting')

p.write_text(s, encoding='utf-8')
print('Patched webui.py (replaced placeholders and inserted hidden components).')
