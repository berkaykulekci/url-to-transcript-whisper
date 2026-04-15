import yt_dlp
import whisper
import os

# 📁 çıktı klasörü
OUTPUT_DIR = "transcripts"
os.makedirs(OUTPUT_DIR, exist_ok=True)

# 🎯 Whisper model (hız/kalite dengesi: base, daha iyi: medium)
model = whisper.load_model("medium")

# 📌 YouTube video linkleri
video_urls = [
    "https://www.youtube.com/watch?v=YoMMh388Vf0",
    "https://www.youtube.com/watch?v=cracUK52zIc",
    "https://www.youtube.com/watch?v=xyXB_RUwwIk",
    "https://www.youtube.com/watch?v=eym67KVI1Q8",
    "https://www.youtube.com/watch?v=hx5L5D0avrc",
    "https://www.youtube.com/watch?v=VE1Jmw8Lreo",
    "https://www.youtube.com/watch?v=_Of7Ea3dlIM",
    "https://www.youtube.com/watch?v=UXzrg_wI-r0",
    "https://www.youtube.com/watch?v=u__zp_hsp3s",
    "https://www.youtube.com/watch?v=igxkhqn04-I",
    "https://www.youtube.com/watch?v=SVbpC5PyAJ8",
    "https://www.youtube.com/watch?v=4RFVB0Q0Pp0",
    "https://www.youtube.com/watch?v=sXAvA8nfYjA",
    "https://www.youtube.com/watch?v=hI0P0XGpHlM",
    "https://www.youtube.com/watch?v=rdUTn3bKr9g"
    
]

def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': 'audio.%(ext)s',
        'quiet': True,
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        title = info.get("title", "video")
        return filename, title

def transcribe(audio_path, title):
    print(f"Transcribing: {title}")
    
    result = model.transcribe(
    audio_path,
    language="tr",
    task="transcribe",
    temperature=0
)

    # dosya adı temizleme
    safe_title = "".join(c for c in title if c.isalnum() or c in " _-").rstrip()
    output_path = os.path.join(OUTPUT_DIR, f"{safe_title}.txt")

    # sadece düz metin transcript
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(result["text"])

    print(f"Saved: {output_path}")

for url in video_urls:
    try:
        audio_file, title = download_audio(url)
        transcribe(audio_file, title)

        # geçici dosyayı sil
        os.remove(audio_file)

    except Exception as e:
        print(f"Hata ({url}): {e}")
