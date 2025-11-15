import os
from indextts.infer_v2 import IndexTTS2  # Import TTS model class
from indic_transliteration import sanscript
from indic_transliteration.sanscript import transliterate

# ---------- Hindi to Hinglish processor ----------
def process_text_for_tts(text):
    try:
        if any('\u0900' <= ch <= '\u097F' for ch in text):
            text = transliterate(text, sanscript.DEVANAGARI, sanscript.ITRANS)
        return text
    except Exception as e:
        print("Error in transliteration:", e)
        return text


# ---------- Initialize IndexTTS2 model ----------
MODEL_DIR = "./checkpoints"  # Path where your models are (same folder you used)
tts = IndexTTS2(model_dir=MODEL_DIR)


# ---------- Function: Generate Voice ----------
def speak_text(text, output_path="output.wav"):
    """Converts chatbot text reply into voice"""
    text = process_text_for_tts(text)  # Handle Hindi → Hinglish
    wav = tts.infer(text=text)
    wav.save(output_path)
    print(f"✅ Audio saved as: {output_path}")
    os.system(output_path)  # Optional: play automatically


# ---------- Example Chatbot Simulation ----------
if __name__ == "__main__":
    while True:
        user_input = input("👤 You: ")
        if user_input.lower() in ["exit", "quit", "stop"]:
            break
        
        # Example chatbot response (replace with your model later)
        bot_reply = "Hi Akshat, I am your AI assistant. How can I help you today?"
        
        print(f"🤖 Bot: {bot_reply}")
        speak_text(bot_reply)  # Convert reply to speech
