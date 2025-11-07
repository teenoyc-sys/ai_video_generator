#!/usr/bin/env python3
"""
AI Video Generator - Quick Start Script
โปรแกรมสร้างวิดีโอด้วย AI แบบฟรี 100%
"""

import os
import sys
import subprocess
import webbrowser
from pathlib import Path

def check_requirements():
    """ตรวจสอบความพร้อมของระบบ"""
    print("🔍 ตรวจสอบความพร้อมของระบบ...")
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ ต้องการ Python 3.8+")
        return False
    
    # Check if required files exist
    required_files = ['app.py', 'requirements.txt', 'templates/index.html']
    for file in required_files:
        if not Path(file).exists():
            print(f"❌ ไม่พบไฟล์ {file}")
            return False
    
    print("✅ ระบบพร้อมใช้งาน")
    return True

def install_dependencies():
    """ติดตั้ง dependencies"""
    print("📦 ติดตั้ง dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], 
                      check=True, capture_output=True)
        print("✅ ติดตั้ง dependencies สำเร็จ")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ ติดตั้ง dependencies ล้มเหลว: {e}")
        return False

def create_directories():
    """สร้างโฟลเดอร์ที่จำเป็น"""
    directories = ['uploads', 'videos_output', 'static/audio']
    for dir_name in directories:
        Path(dir_name).mkdir(exist_ok=True)
    print("✅ สร้างโฟลเดอร์สำเร็จ")

def check_env_file():
    """ตรวจสอบไฟล์ .env"""
    env_file = Path(".env")
    if not env_file.exists():
        print("⚙️  สร้างไฟล์ .env...")
        with open(".env.example", "r") as example:
            env_content = example.read()
        with open(".env", "w") as env:
            env.write(env_content)
        print("✅ สร้างไฟล์ .env สำเร็จ")
        print("⚠️  กรุณาแก้ไข PIKA_API_KEY ในไฟล์ .env")
        print("   ไปที่: https://pika.art/ เพื่อสมัคร API Key ฟรี")
    else:
        # Check if API key is set
        with open(".env", "r") as env:
            content = env.read()
            if "your_pika_api_key_here" in content:
                print("⚠️  ยังไม่ได้ตั้งค่า PIKA_API_KEY ในไฟล์ .env")
            else:
                print("✅ PIKA_API_KEY ตั้งค่าแล้ว")

def start_application():
    """เริ่มต้นแอปพลิเคชัน"""
    print("🚀 เริ่มต้น AI Video Generator...")
    print("🌐 เปิดเบราว์เซอร์ไปที่: http://localhost:5000")
    print("⏹️  กด Ctrl+C เพื่อหยุดแอปพลิเคชัน")
    print("=" * 50)
    
    try:
        # Open browser
        webbrowser.open("http://localhost:5000")
        
        # Start Flask app
        subprocess.run([sys.executable, "app.py"])
    except KeyboardInterrupt:
        print("\n👋 หยุดแอปพลิเคชันแล้ว")
    except Exception as e:
        print(f"❌ เกิดข้อผิดพลาด: {e}")

def main():
    """Main function"""
    print("🎬 AI Video Generator")
    print("====================")
    print("สร้างวิดีโอด้วย AI แบบฟรี 100%")
    print("=" * 50)
    
    # Check requirements
    if not check_requirements():
        print("\n❌ ระบบไม่พร้อมใช้งาน")
        input("กด Enter เพื่อออก...")
        return
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ ไม่สามารถติดตั้ง dependencies ได้")
        input("กด Enter เพื่อออก...")
        return
    
    # Create directories
    create_directories()
    
    # Check .env file
    check_env_file()
    
    print("\n🎉 เตรียมความพร้อมเรียบร้อย!")
    print("💡 เคล็ดลับ:")
    print("   - ใช้รูปภาพขนาดเล็ก (< 2MB) เพื่อการประมวลผลเร็ว")
    print("   - วิดีโอสั้นๆ (5-10 วินาที) จะสร้างเร็วกว่า")
    print("   - Free tier ของ Pika Labs ให้ 80 credits/เดือน")
    print()
    
    input("กด Enter เพื่อเริ่มต้น...")
    
    # Start application
    start_application()

if __name__ == "__main__":
    main()