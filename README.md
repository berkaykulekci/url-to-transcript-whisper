# YouTube Video Transcription with Whisper

Bu proje, YouTube videolarını otomatik olarak indirip, OpenAI'ın Whisper modelini kullanarak Türkçe transkripsiyonlarını (metne dönüştürme) oluşturur.

## 🚀 Özellikler

- **Otomatik İndirme:** `yt-dlp` kullanarak videoların ses dosyalarını çeker.
- **Yüksek Doğruluk:** OpenAI Whisper'ın `medium` modelini kullanarak kaliteli sonuçlar verir.
- **Dil Desteği:** Özellikle Türkçe (`language="tr"`) transkripsiyon için yapılandırılmıştır.
- **Temizlik:** İşlem bittikten sonra geçici ses dosyalarını otomatik olarak siler.
- **Düzenli Çıktı:** Transkriptleri video başlıklarına göre `transcripts/` klasörüne kaydeder.

## 🛠️ Kurulum

1. **Bağımlılıkları Yükleyin:**
   Proje için gerekli olan Python kütüphanelerini yükleyin:
   ```bash
   pip install -r requirements.txt
   ```

2. **FFmpeg Yüklü Olmalıdır:**
   Whisper ve ses işleme işlemleri için sisteminizde `ffmpeg` yüklü olması gerekir.
   - **macOS:** `brew install ffmpeg`
   - **Ubuntu/Debian:** `sudo apt update && sudo apt install ffmpeg`

## 📂 Dosya Yapısı

- `main.py`: Ana uygulama kodu ve video listesi.
- `transcripts/`: Oluşturulan metin dosyalarının kaydedildiği klasör.
- `audio.*`: İşlem sırasında oluşturulan geçici ses dosyası (otomatik silinir).

## 🚀 Kullanım

1. `main.py` içerisindeki `video_urls` listesine transkripsiyonunu istediğiniz YouTube linklerini ekleyin.
2. Programı çalıştırın:
   ```bash
   python main.py
   ```

## ⚙️ Ayarlar

- **Model Seçimi:** Varsayılan olarak `medium` modeli kullanılır. Daha hızlı bir işlem için `base`, daha yüksek doğruluk için `large` olarak değiştirilebilir.
  ```python
  model = whisper.load_model("medium")
  ```
- **Çıktı Klasörü:** `OUTPUT_DIR = "transcripts"` değişkeninden değiştirilebilir.

## 📄 Lisans
Bu proje geliştirme ve kişisel kullanım amaçlıdır.
