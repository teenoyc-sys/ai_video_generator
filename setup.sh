#!/bin/bash

# AI Video Generator - Setup Script
# สำหรับติดตั้งและเริ่มต้น AI Video Generator

echo "🎬 AI Video Generator Setup"
echo "=============================="

# Check Python version
echo "🔍 ตรวจสอบ Python version..."
python_version=$(python3 --version 2>&1)
if [[ $? -eq 0 ]]; then
    echo "✅ $python_version"
else
    echo "❌ ไม่พบ Python3 กรุณาติดตั้ง Python 3.8+ ก่อน"
    exit 1
fi

# Check pip
echo "🔍 ตรวจสอบ pip..."
if command -v pip3 &> /dev/null; then
    echo "✅ pip พร้อมใช้งาน"
else
    echo "❌ ไม่พบ pip3 กรุณาติดตั้ง pip3 ก่อน"
    exit 1
fi

# Install Python dependencies
echo "📦 ติดตั้ง Python dependencies..."
pip3 install -r requirements.txt
if [[ $? -eq 0 ]]; then
    echo "✅ ติดตั้ง dependencies สำเร็จ"
else
    echo "❌ ติดตั้ง dependencies ล้มเหลว"
    exit 1
fi

# Check FFmpeg
echo "🔍 ตรวจสอบ FFmpeg..."
if command -v ffmpeg &> /dev/null; then
    ffmpeg_version=$(ffmpeg -version | head -n1)
    echo "✅ $ffmpeg_version"
else
    echo "⚠️  ไม่พบ FFmpeg กำลังติดตั้ง..."
    
    # Try to install FFmpeg based on OS
    if [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "📦 ติดตั้ง FFmpeg สำหรับ Linux..."
        sudo apt update && sudo apt install -y ffmpeg
    elif [[ "$OSTYPE" == "darwin"* ]]; then
        echo "📦 ติดตั้ง FFmpeg สำหรับ macOS..."
        if command -v brew &> /dev/null; then
            brew install ffmpeg
        else
            echo "❌ ไม่พบ Homebrew กรุณาติดตั้ง Homebrew ก่อน: https://brew.sh/"
            exit 1
        fi
    else
        echo "❌ ไม่สามารถติดตั้ง FFmpeg อัตโนมัติได้"
        echo "กรุณาติดตั้ง FFmpeg ด้วยตนเองจาก: https://ffmpeg.org/download.html"
        exit 1
    fi
fi

# Create necessary directories
echo "📁 สร้างโฟลเดอร์ที่จำเป็น..."
mkdir -p uploads videos_output static/audio/templates
echo "✅ สร้างโฟลเดอร์สำเร็จ"

# Create .env file if it doesn't exist
if [[ ! -f .env ]]; then
    echo "⚙️  สร้างไฟล์ .env..."
    cp .env.example .env
    echo "✅ สร้างไฟล์ .env สำเร็จ"
    echo ""
    echo "⚠️  สำคัญ: กรุณาแก้ไขไฟล์ .env เพื่อเพิ่ม Pika Labs API Key"
    echo "   1. ไปที่ https://pika.art/ และสมัครบัญชีฟรี"
    echo "   2. ไปที่ Settings > API เพื่อสร้าง API Key"
    echo "   3. แก้ไข PIKA_API_KEY ในไฟล์ .env"
    echo ""
fi

# Add sample audio files message
echo "🎵 เพิ่มเพลงประกอบ (ถ้าต้องการ):"
echo "   - เพิ่มไฟล์เสียง (.mp3, .wav) ในโฟลเดอร์ static/audio/"
echo "   - ไฟล์เสียงจะแสดงในรายการเพลงให้เลือก"
echo ""

# Create a simple start script
cat > start.sh << 'EOF'
#!/bin/bash
echo "🚀 เริ่มต้น AI Video Generator..."
echo "เปิดเบราว์เซอร์ไปที่: http://localhost:5000"
python3 app.py
EOF

chmod +x start.sh
echo "✅ สร้างไฟล์ start.sh สำเร็จ"

echo ""
echo "🎉 ติดตั้งเสร็จสิ้น!"
echo "=================="
echo ""
echo "📋 ขั้นตอนต่อไป:"
echo "1. แก้ไข PIKA_API_KEY ในไฟล์ .env"
echo "2. เพิ่มเพลงประกอบในโฟลเดอร์ static/audio (ถ้าต้องการ)"
echo "3. เริ่มต้นแอปพลิเคชัน:"
echo "   ./start.sh"
echo "   หรือ: python3 app.py"
echo ""
echo "🌐 เปิดเบราว์เซอร์ไปที่: http://localhost:5000"
echo ""
echo "💡 เคล็ดลับ:"
echo "   - Free tier ของ Pika Labs ให้ 80 credits/เดือน (16 วิดีโอ)"
echo "   - ใช้รูปภาพขนาดเล็ก (< 2MB) เพื่อการประมวลผลเร็ว"
echo "   - วิดีโอสั้นๆ (5-10 วินาที) จะสร้างเร็วกว่า"
echo ""
echo "🎬 ขอให้สนุกกับการสร้างวิดีโอด้วย AI!"