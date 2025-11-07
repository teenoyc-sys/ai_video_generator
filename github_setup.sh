#!/bin/bash

# GitHub Setup Script for AI Video Generator
# สำหรับอัพโหลดโปรเจกต์ไปยัง GitHub และ deploy

echo "🚀 AI Video Generator - GitHub Setup Script"
echo "============================================"

# ตรวจสอบว่า git ติดตั้งแล้วหรือยัง
if ! command -v git &> /dev/null; then
    echo "❌ Git ไม่ได้ติดตั้ง กรุณาติดตั้ง Git ก่อน"
    exit 1
fi

# ตรวจสอบว่า repository ถูก initialize แล้วหรือยัง
if [ ! -d ".git" ]; then
    echo "📁 กำลังตั้งค่า Git repository..."
    git init
    echo "✅ Git repository พร้อมใช้งาน"
fi

# เพิ่มไฟล์ทั้งหมดใน .gitignore
if [ -f ".gitignore" ]; then
    echo "🔒 เพิ่มไฟล์ที่จะไม่อัพโหลด (ตาม .gitignore)..."
else
    echo "⚠️  ไม่พบ .gitignore - กำลังสร้างใหม่..."
    cat > .gitignore << EOF
# Environment files (contains sensitive API keys)
.env
.env.local
.env.production

# Python cache and build files
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
.env/
.venv/
env/
venv/
ENV/
env.bak/
venv.bak/

# IDE and editor files
.vscode/
.idea/
*.swp
*.swo
*~

# Operating system files
.DS_Store
.DS_Store?
._*
.Spotlight-V100
.Trashes
ehthumbs.db
Thumbs.db

# Upload and output directories
uploads/
videos_output/
static/audio/

# Logs
*.log
logs/

# Database files
*.db
*.sqlite
*.sqlite3

# Temporary files
*.tmp
*.temp

# API keys and secrets
config.py
secrets.py
EOF
    echo "✅ สร้าง .gitignore เรียบร้อย"
fi

# เพิ่มไฟล์ทั้งหมด
echo "📋 กำลังเพิ่มไฟล์ใน Git..."
git add .

# Commit
echo "💾 กำลัง Commit..."
git commit -m "🤖 Add AI Video Generator - Free AI video generation tool

✨ Features:
- Upload product/reference images for AI concept generation
- Free video generation using Pika Labs API (80 credits/month)
- Add background music, text, and logos
- Merge multiple video clips
- Web interface in Thai language
- No credit top-ups required

🚀 Ready for deployment on Render, Railway, or Heroku"

echo ""
echo "🎉 Git setup เรียบร้อยแล้ว!"
echo ""
echo "📝 ขั้นตอนต่อไป:"
echo "1. ไปที่ https://github.com และสร้าง repository ใหม่"
echo "2. ใช้คำสั่ง: git remote add origin [YOUR_REPO_URL]"
echo "3. ใช้คำสั่ง: git push -u origin main"
echo ""
echo "🌐 สำหรับ deploy แบบฟรี:"
echo "- Render.com: https://render.com (แนะนำ)"
echo "- Railway.app: https://railway.app"
echo ""
echo "📖 ดูรายละเอียดเพิ่มเติมในไฟล์ DEPLOYMENT.md"