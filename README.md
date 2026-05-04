# AudioToText
Simple audio transcription tool that converts audio files to Obsidian-compatible Markdown using OpenAI Whisper.

## Prerequisites
- Python 3.3+ (native `venv` support)
- ffmpeg (required for Whisper audio processing)
- pip (Python package manager)

## Setup
1. Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # Linux/macOS
# Windows: venv\Scripts\activate
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Install ffmpeg:
- Ubuntu/Debian: `sudo apt install ffmpeg`
- macOS: `brew install ffmpeg`
- Windows: Download from [ffmpeg official site](https://ffmpeg.org/download.html)

## Usage
1. Activate venv (if not active):
```bash
source venv/bin/activate
```
2. Run transcription with your audio file path:
```bash
python transcribe.py /path/to/audio.mp3
```
3. Deactivate venv (optional):
```bash
deactivate
```

## Output
- Transcriptions are saved to the `output/` directory
- Files are named after the input audio (e.g., `talk.mp3` → `output/talk.md`)
- Markdown includes Obsidian frontmatter (`title`, `date`, `type`) and full transcription text

## Notes
- First run downloads the Whisper `base` model (~140MB), cached for subsequent runs
- Supports all ffmpeg-compatible audio formats (mp3, wav, m4a, etc.)
- To use a different Whisper model, edit the `whisper.load_model("base")` line in `transcribe.py`
