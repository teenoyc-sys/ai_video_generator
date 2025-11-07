# 🌐 การอัพโหลดไป GitHub และใช้งานออนไลน์

## 📋 วิธีการอัพโหลดไป GitHub

### 1. สร้าง Repository ใหม่ใน GitHub
```bash
# 1. เข้าไปที่ https://github.com และ login
# 2. คลิก "New repository" หรือ "Create repository"
# 3. ตั้งชื่อ repository เช่น "ai-video-generator"
# 4. เลือก "Public" (สำหรับใช้งานฟรี)
# 5. คลิก "Create repository"
```

### 2. อัพโหลดไฟล์ด้วย GitHub Desktop (แนะนำ)
```bash
# หรือใช้ command line
git clone [YOUR_REPOSITORY_URL]
cd ai-video-generator
git add .
git commit -m "Add AI Video Generator - Free AI video generation tool"
git push origin main
```

### 3. อัพโหลดด้วย GitHub Web Interface
```bash
# ไปที่ repository ที่สร้างแล้ว
# 1. คลิก "uploading an existing file" หรือ "Add file" > "Upload files"
# 2. ลากไฟล์ทั้งหมดจากโฟลเดอร์ ai_video_generator ลงไป
# 3. เพิ่ม commit message: "Add AI Video Generator"
# 4. คลิก "Commit changes"
```

## 🚀 ตัวเลือกการ Deploy (ใช้งานฟรี)

### ตัวเลือกที่ 1: Render.com (แนะนำ - 100% ฟรี)
```bash
# 1. ไปที่ https://render.com
# 2. Connect กับ GitHub repository
# 3. สร้าง "Web Service"
# 4. เลือก repository ของคุณ
# 5. ตั้งค่า:
#    - Build Command: pip install -r requirements.txt
#    - Start Command: python app.py
# 6. เพิ่ม environment variable: PIKA_API_KEY=your_api_key
# 7. คลิก "Create Web Service"
# ✅ ได้ URL แบบ: https://your-app-name.onrender.com
```

### ตัวเลือกที่ 2: Railway.app (ฟรีสำหรับ hobby)
```bash
# 1. ไปที่ https://railway.app
# 2. Login ด้วย GitHub
# 3. คลิก "New Project" > "Deploy from GitHub repo"
# 4. เลือก repository
# 5. เพิ่ม environment variable: PIKA_API_KEY
# ✅ ได้ URL แบบ: https://your-app-name.railway.app
```

### ตัวเลือกที่ 3: Heroku (มีค่าใช้จ่าย $5/เดือน)
```bash
# 1. ติดตั้ง Heroku CLI
# 2. Login: heroku login
# 3. สร้าง app: heroku create your-app-name
# 4. Push code: git push heroku main
# 5. เพิ่ม config: heroku config:set PIKA_API_KEY=your_key
# ✅ ได้ URL แบบ: https://your-app-name.herokuapp.com
```

## 📝 ไฟล์ที่จำเป็นสำหรับ Deployment

### ✅ ไฟล์ที่สร้างเรียบร้อยแล้ว:
- `requirements.txt` - Python dependencies
- `.gitignore` - ไฟล์ที่ต้องไม่อัพโหลด
- `runtime.txt` - Python version
- `Procfile` - สำหรับ Heroku

## 🔧 การตั้งค่าหลัง Deploy

### 1. เพิ่ม Environment Variables
```bash
# เพิ่มใน hosting platform:
PIKA_API_KEY=your_actual_api_key_from_pika_art
SECRET_KEY=ai_video_generator_secret_key_2025
FLASK_ENV=production
```

### 2. ทดสอบการใช้งาน
```bash
# เปิด URL ที่ได้จาก hosting platform
# ทดสอบการอัพโหลดรูปภาพ
# ทดสอบการสร้างวิดีโอ AI
```

## 🌟 ข้อดีของการ Deploy ออนไลน์

### ✅ ข้อดี:
- **แชร์ได้ทั่วโลก** - คนอื่นใช้งานได้
- **ไม่ต้องติดตั้ง Python** - เข้าใช้ผ่าน browser
- **ประหยัด** - ใช้ hosting ฟรี
- **ปลอดภัย** - ใช้ HTTPS
- **เสถียร** - server มี uptime สูง

### ⚠️ ข้อจำกัด:
- **ต้องเชื่อมต่อเน็ต** - ใช้งานได้เฉพาะออนไลน์
- **API ข้างนอก** - ต้องใช้ Pika Labs API
- **ขนาดไฟล์** - จำกัดการอัพโหลด

## 💡 เคล็ดลับการใช้งาน

### การแชร์ให้เพื่อน:
```bash
# แชร์ลิงก์ URL เช่น:
# "ลองเล่นโปรแกรมสร้างวิดีโอ AI ฟรีนะ:
# https://my-ai-video-generator.onrender.com"
```

### การประหยัด API:
```bash
# ใช้งานอย่างมีวินีย
# ดูเครดิตที่เหลือที่ https://pika.art/dashboard
# หยุดใช้งานเมื่อไม่จำเป็น
```
