# AI Video Generator - Demo Instructions

## 🚀 เริ่มต้นใช้งานง่าย

### วิธีที่ 1: ใช้ Setup Script
```bash
# Linux/macOS
chmod +x setup.sh
./setup.sh

# Windows
bash setup.sh
```

### วิธีที่ 2: ใช้ Quick Start
```bash
python3 run.py
```

### วิธีที่ 3: Manual Setup
```bash
# 1. ติดตั้ง dependencies
pip3 install -r requirements.txt

# 2. ตั้งค่า environment
cp .env.example .env
# แก้ไข PIKA_API_KEY ในไฟล์ .env

# 3. เริ่มต้นแอปพลิเคชัน
python3 app.py
```

## 📸 การใช้งาน Demo

1. **เปิดเบราว์เซอร์** ไปที่ http://localhost:5000
2. **อัพโหลดรูปภาพ** (รองรับ JPG, PNG, GIF)
3. **เลือกเพลงประกอบ** (ถ้ามีในโฟลเดอร์ static/audio)
4. **ใส่ข้อความ** ที่ต้องการแสดงบนวิดีโอ
5. **อัพโหลดโลโก้** (ถ้าต้องการ)
6. **คลิก "สร้างวิดีโอด้วย AI"**
7. **รอให้ AI ประมวลผล** (ประมาณ 1-3 นาที)
8. **ดาวน์โหลดวิดีโอ** ที่สร้างเสร็จ

## 🎵 เพิ่มเพลงประกอบ

เพื่อใช้เพลงประกอบ กรุณา:

1. **เพิ่มไฟล์เสียง** ในโฟลเดอร์ `static/audio/`
2. **รองรับรูปแบบ**: .mp3, .wav
3. **ขนาดไฟล์**: ไม่เกิน 10MB
4. **ชื่อไฟล์**: ใช้ชื่อที่เข้าใจง่าย

```bash
# ตัวอย่าง
static/audio/background_music.mp3
static/audio/energetic_beat.wav
static/audio/soft_melody.mp3
```

## 🔑 การตั้งค่า Pika Labs API

### ขั้นตอนที่ 1: สมัครบัญชีฟรี
1. ไปที่ https://pika.art/
2. คลิก "Sign Up"
3. สมัครด้วย email
4. ยืนยัน email address

### ขั้นตอนที่ 2: สร้าง API Key
1. เข้าสู่ระบบ
2. ไปที่ Settings
3. คลิก "API" tab
4. คลิก "Create New API Key"
5. ตั้งชื่อ API key (เช่น "AI Video Generator")
6. คัดลอก API key

### ขั้นตอนที่ 3: ตั้งค่าในแอปพลิเคชัน
1. เปิดไฟล์ `.env`
2. แก้ไขบรรทัด: `PIKA_API_KEY=your_pika_api_key_here`
3. ใส่ API key ที่คัดลอกมา
4. บันทึกไฟล์

## 💰 การใช้ Credits ฟรี

- **Free Tier**: 80 credits/เดือน
- **Turbo Model**: 5 credits/วิดีโอ
- **วิดีโอที่สร้างได้**: ~16 วิดีโอ/เดือน
- **คุณภาพ**: HD (720p-1080p)
- **ความยาว**: 3-5 วินาที
- **ไม่มี Watermark**: ✅
- **ใช้เชิงพาณิชย์**: ✅

## 🛠️ การแก้ไขปัญหา

### ปัญหา: "FFmpeg not found"
```bash
# Ubuntu/Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows
# ดาวน์โหลดจาก https://ffmpeg.org/download.html
# และเพิ่ม PATH
```

### ปัญหา: "API connection failed"
1. ตรวจสอบ internet connection
2. ตรวจสอบ API key ในไฟล์ .env
3. เช็ค quota ที่เหลือใน Pika Labs

### ปัญหา: "Video processing failed"
1. ตรวจสอบขนาดรูปภาพ (< 2MB แนะนำ)
2. ตรวจสอบรูปแบบไฟล์ (JPG, PNG, GIF)
3. ตรวจสอบ disk space

## 📱 การใช้งานบน Mobile

1. **เปิดเบราว์เซอร์** บนมือถือ
2. **ไปที่** http://your-computer-ip:5000
   - ตัวอย่าง: http://192.168.1.100:5000
3. **อัพโหลดรูปภาพ** จากแกลเลอรี่
4. **สร้างวิดีโอ** เหมือนบนคอมพิวเตอร์

## 🎬 เคล็ดลับการสร้างวิดีโอที่ดี

### รูปภาพ
- **ขนาด**: 800x600 - 1920x1080 pixels
- **คุณภาพ**: ชัดเจน ไม่เบลอ
- **แสง**: สว่างเพียงพอ
- **เนื้อหา**: มี subject ชัดเจน

### ข้อความ
- **ความยาว**: ไม่เกิน 20 ตัวอักษร
- **ภาษา**: ไทยหรืออังกฤษ
- **สี**: ใช้สีที่เด่นชัด (ขาว, เหลือง, แดง)
- **ตำแหน่ง**: ด้านล่างหรือกลาง

### โลโก้
- **ขนาด**: ไม่เกิน 200x200 pixels
- **รูปแบบ**: PNG (มีพื้นหลังโปร่งใส)
- **ตำแหน่ง**: มุมขวาบนแนะนำ

## 📊 Performance Optimization

- **ใช้รูปภาพเล็ก**: ประมวลผลเร็วกว่า
- **วิดีโอสั้น**: ใช้ credits น้อยกว่า
- **ปิดแอปอื่น**: ประหยัด RAM
- **ใช้ SSD**: เขียนไฟล์เร็วกว่า

## 🔒 ความปลอดภัย

- ไฟล์อัพโหลดถูกตรวจสอบและ sanitized
- ไม่เก็บข้อมูลผู้ใช้ในฐานข้อมูล
- API keys เก็บใน environment variables
- ไฟล์ชั่วคราวถูกลบอัตโนมัติ

## 📞 การสนับสนุน

หากมีปัญหาหรือต้องการความช่วยเหลือ:

1. **ตรวจสอบ logs** ใน terminal
2. **ดู browser console** (F12)
3. **ตรวจสอบ documentation** ใน README.md
4. **สร้าง issue** ใน repository

---

**🎉 ขอให้สนุกกับการสร้างวิดีโอด้วย AI!**

**Created by MiniMax Agent - AI Video Generator Team**