from pathlib import Path
p = Path(r"C:\Users\Akshat jain\OneDrive\Desktop\index-tts\webui.py")
s = p.read_text(encoding='utf-8')
# Replace cmd_args.gui_seg_tokens with a gr component name
if 'cmd_args.gui_seg_tokens' in s:
    s = s.replace('cmd_args.gui_seg_tokens', 'gui_seg_tokens_component')
else:
    print('cmd_args.gui_seg_tokens not found; aborting')

# Insert gui_seg_tokens_component after emo_random definition if present
anchor = 'emo_random = gr.Checkbox(label="emo_random", value=False, visible=False)'
if anchor in s:
    s = s.replace(anchor, anchor + '\n    gui_seg_tokens_component = gr.Number(value=cmd_args.gui_seg_tokens, visible=False)')
    print('Inserted gui_seg_tokens_component')
else:
    print('emo_random anchor not found; aborting insert')

p.write_text(s, encoding='utf-8')
print('Patched webui.py (replaced cmd_args.gui_seg_tokens and inserted gui_seg_tokens_component).')
