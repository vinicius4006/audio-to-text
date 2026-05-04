import sys
import whisper
from datetime import datetime
import os

def main():
    if len(sys.argv) != 2:
        print("Usage: python transcribe.py <audio_file>")
        sys.exit(1)
    
    audio_path = sys.argv[1]
    if not os.path.exists(audio_path):
        print(f"Error: File {audio_path} not found.")
        sys.exit(1)
    
    model = whisper.load_model("base")
    result = model.transcribe(audio_path)
    
    audio_basename = os.path.splitext(os.path.basename(audio_path))[0]
    os.makedirs("output", exist_ok=True)
    output_path = os.path.join("output", f"{audio_basename}.md")
    
    current_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    md_content = f"""---
title: {audio_basename}
date: {current_date}
type: audio-transcription
---

# {audio_basename}

{result["text"]}
"""
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(md_content)
    
    print(f"Transcription saved to {output_path}")

if __name__ == "__main__":
    main()
