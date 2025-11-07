# AI Video Generator - สร้างวิดีโอด้วย AI ฟรี 100%

🎬 **โปรแกรมสร้างวิดีโอมืออาชีพด้วย AI แบบฟรี 100%**

## ✨ ฟีเจอร์เด่น

- **🖼️ อัพโหลดรูปภาพ**: รองรับ JPG, PNG, GIF
- **🤖 AI สร้างคอนเซ็ปต์**: ใช้ Pika Labs API (ฟรี 80 credits/เดือน)
- **🎵 เพิ่มเพลงประกอบ**: เลือกเพลงจากฐานข้อมูล
- **📝 เพิ่มข้อความ**: ปรับแต่งตำแหน่ง สี ขนาด
- **🏷️ เพิ่มโลโก้**: วางตำแหน่งโลโก้ได้หลายตำแหน่ง
- **🎞️ รวมวิดีโอ**: รวมคลิปหลายๆ คลิปเข้าด้วยกัน
- **💾 ดาวน์โหลด**: ดาวน์โหลดวิดีโอคุณภาพสูง

## 🛠️ เทคโนโลยี

- **Frontend**: HTML5, CSS3, JavaScript (Bootstrap 5)
- **Backend**: Python Flask
- **AI Video**: Pika Labs API (Free tier)
- **Video Processing**: MoviePy, FFmpeg
- **File Management**: Werkzeug

## 📋 ความต้องการระบบ

- Python 3.8+
- FFmpeg
- 4GB+ RAM
- Internet connection (สำหรับ AI API)

## 🚀 การติดตั้ง

### 1. Clone โปรเจ็ค
```bash
git clone <repository-url>
cd ai_video_generator
```

### 2. ติดตั้ง Dependencies
```bash
pip install -r requirements.txt
```

### 3. ติดตั้ง FFmpeg
**Windows:**
- ดาวน์โหลดจาก https://ffmpeg.org/download.html
- เพิ่ม PATH ใน Environment Variables

**macOS:**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt update
sudo apt install ffmpeg
```

### 4. ตั้งค่า Environment Variables
```bash
cp .env.example .env
```

แก้ไขไฟล์ `.env`:
```env
PIKA_API_KEY=your_pika_api_key_here
FLASK_ENV=development
```

### 5. เพิ่มเพลงประกอบ (ถ้าต้องการ)
```bash
# เพิ่มไฟล์เสียงในโฟลเดอร์ static/audio/
# รองรับ: .mp3, .wav
```

### 6. เริ่มต้นแอปพลิเคชัน
```bash
python app.py
```

เปิดเบราว์เซอร์ไปที่: http://localhost:5000

## 🔑 การใช้งาน Pika Labs API

### สมัคร Pika Labs (ฟรี)
1. ไปที่ https://pika.art/
2. สมัครบัญชีฟรี
3. ไปที่ Settings > API
4. คัดลอก API Key
5. ใส่ในไฟล์ `.env`

### Free Tier Limits
- **80 credits/เดือน** (ฟรี)
- **16 วิดีโอ/เดือน** (Turbo model)
- **ไม่มี watermark**
- **ใช้เชิงพาณิชย์ได้**

## 📁 โครงสร้างโปรเจ็ค

```
ai_video_generator/
├── app.py                 # Flask backend
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── README.md             # Documentation
├── templates/
│   └── index.html        # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   ├── js/
│   │   └── app.js        # Frontend JavaScript
│   └── audio/            # Background music files
├── uploads/              # Uploaded images
└── videos_output/        # Generated videos
```

## 🎯 วิธีการใช้งาน

1. **อัพโหลดรูปภาพ**: ลากไฟล์หรือคลิกเพื่อเลือกรูป
2. **เลือกเพลง**: เลือกเพลงประกอบจากรายการ
3. **เพิ่มข้อความ**: ใส่ข้อความและเลือกตำแหน่ง
4. **อัพโหลดโลโก้** (ถ้าต้องการ): เลือกไฟล์โลโก้
5. **สร้างวิดีโอ**: คลิกปุ่ม "สร้างวิดีโอด้วย AI"
6. **ดาวน์โหลด**: ดาวน์โหลดวิดีโอที่สร้างเสร็จ

## 🔧 การปรับแต่ง

### เปลี่ยนขนาดวิดีโอ
ใน `app.py` แก้ไข:
```python
image_clip = image_clip.resize((1920, 1080))  # 1080p
```

### เปลี่ยนระยะเวลาวิดีโอ
```python
image_clip = image_clip.set_duration(10)  # 10 วินาที
```

### เพิ่มเอฟเฟกต์
```python
# เพิ่ม fade in/out
final_video = final_video.fadein(1).fadeout(1)
```

## 🐛 การแก้ไขปัญหา

### Error: FFmpeg not found
```bash
# เช็ค FFmpeg installation
ffmpeg -version

# ถ้าไม่พบ ให้ติดตั้งใหม่
```

### Error: Pika API connection failed
1. เช็ค API key ใน `.env`
2. เช็ค internet connection
3. เช็ค quota ที่เหลือ

### Video ไม่แสดงผล
1. เช็คไฟล์ในโฟลเดอร์ `videos_output/`
2. เช็ค browser console สำหรับ JavaScript errors
3. เช็ค Flask logs

## 📊 Performance Tips

- ใช้รูปภาพขนาดเล็ก (< 2MB) เพื่อการประมวลผลเร็ว
- วิดีโอสั้นๆ (5-10 วินาที) จะประมวลผลเร็วกว่า
- ปิดแท็บเบราว์เซอร์อื่นๆ ขณะสร้างวิดีโอ

## 🔒 ความปลอดภัย

- ไฟล์อัพโหลดถูกตรวจสอบประเภทและขนาด
- ไฟล์ชื่อถูก sanitized
- ไม่เก็บข้อมูลส่วนตัวของผู้ใช้
- API keys ถูกเก็บใน environment variables

## 🤝 การสนับสนุน

หากมีปัญหาหรือต้องการความช่วยเหลือ:

1. ตรวจสอบ documentation นี้ก่อน
2. ดู logs ใน terminal
3. ตรวจสอบ browser console
4. สร้าง issue ใน repository

## 📄 License

MIT License - ใช้งานฟรี เชิงพาณิชย์ได้

## 🎉 ขอบคุณ

สร้างด้วย ❤️ โดย AI Video Generator Team