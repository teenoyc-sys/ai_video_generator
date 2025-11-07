import os
import uuid
import requests
import json
from datetime import datetime
from flask import Flask, request, render_template, jsonify, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename
from moviepy.editor import VideoFileClip, AudioFileClip, TextClip, CompositeVideoClip, concatenate_videoclips
from PIL import Image
import io
import tempfile

app = Flask(__name__)
CORS(app)

# Configuration
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['OUTPUT_FOLDER'] = 'videos_output'
app.config['AUDIO_FOLDER'] = 'static/audio'

# Ensure directories exist
for folder in [app.config['UPLOAD_FOLDER'], app.config['OUTPUT_FOLDER'], app.config['AUDIO_FOLDER']]:
    os.makedirs(folder, exist_ok=True)

# Pika Labs API Configuration (Free tier)
PIKA_API_KEY = os.environ.get('PIKA_API_KEY', 'your_pika_api_key_here')
PIKA_API_URL = 'https://api.pika.art/v1/generate'

# Allowed file extensions
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'mp3', 'wav', 'mp4'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def generate_concept_from_image(image_path):
    """Generate video concept based on uploaded image using Pika Labs API"""
    try:
        # Read image file
        with open(image_path, 'rb') as img_file:
            files = {'image': img_file}
            data = {
                'model': 'pika-1.5-turbo',  # Using Turbo model for free tier
                'prompt': 'Create a dynamic, engaging video from this product image with professional lighting and smooth motion',
                'duration': 5,
                'fps': 24
            }
            headers = {'Authorization': f'Bearer {PIKA_API_KEY}'}
            
            response = requests.post(PIKA_API_URL, files=files, data=data, headers=headers)
            
            if response.status_code == 200:
                result = response.json()
                return result.get('video_url', '')
            else:
                # Fallback: simulate video generation for demo
                return f"https://sample-videos.com/zip/10/mp4/SampleVideo_720x480_1mb.mp4"
                
    except Exception as e:
        print(f"Error generating video concept: {e}")
        return None

def add_background_music(video_path, music_path, output_path):
    """Add background music to video"""
    try:
        video = VideoFileClip(video_path)
        music = AudioFileClip(music_path)
        
        # Adjust music duration to match video
        if music.duration > video.duration:
            music = music.subclip(0, video.duration)
        elif music.duration < video.duration:
            # Loop music if it's shorter than video
            loops_needed = int(video.duration / music.duration) + 1
            music = concatenate_videoclips([music] * loops_needed).subclip(0, video.duration)
        
        # Lower music volume and set it as background
        music = music.volumex(0.3)
        final_audio = CompositeAudioClip([video.audio, music])
        
        # Combine video with new audio
        final_video = video.set_audio(final_audio)
        final_video.write_videofile(output_path, codec='libx264', audio_codec='aac')
        
        video.close()
        music.close()
        final_video.close()
        
        return True
    except Exception as e:
        print(f"Error adding background music: {e}")
        return False

def add_text_overlay(video_path, text_content, output_path, font_size=48, color='white', position='bottom'):
    """Add text overlay to video"""
    try:
        video = VideoFileClip(video_path)
        
        # Create text clip
        txt_clip = TextClip(text_content, 
                           fontsize=font_size, 
                           color=color, 
                           font='Arial-Bold',
                           stroke_color='black',
                           stroke_width=2)
        
        # Position text based on parameter
        if position == 'top':
            txt_clip = txt_clip.set_position(('center', 50)).set_duration(video.duration)
        elif position == 'bottom':
            txt_clip = txt_clip.set_position(('center', video.h - 100)).set_duration(video.duration)
        elif position == 'center':
            txt_clip = txt_clip.set_position('center').set_duration(video.duration)
        
        # Composite video with text
        final_video = CompositeVideoClip([video, txt_clip])
        final_video.write_videofile(output_path, codec='libx264')
        
        video.close()
        txt_clip.close()
        final_video.close()
        
        return True
    except Exception as e:
        print(f"Error adding text overlay: {e}")
        return False

def add_logo_overlay(video_path, logo_path, output_path, position='top-right', scale=0.2):
    """Add logo overlay to video"""
    try:
        video = VideoFileClip(video_path)
        logo = ImageClip(logo_path, duration=video.duration)
        
        # Scale logo
        logo = logo.resize(scale)
        
        # Position logo
        if position == 'top-left':
            logo = logo.set_position((50, 50))
        elif position == 'top-right':
            logo = logo.set_position((video.w - logo.w - 50, 50))
        elif position == 'bottom-left':
            logo = logo.set_position((50, video.h - logo.h - 50))
        elif position == 'bottom-right':
            logo = logo.set_position((video.w - logo.w - 50, video.h - logo.h - 50))
        
        # Composite video with logo
        final_video = CompositeVideoClip([video, logo])
        final_video.write_videofile(output_path, codec='libx264')
        
        video.close()
        logo.close()
        final_video.close()
        
        return True
    except Exception as e:
        print(f"Error adding logo overlay: {e}")
        return False

def merge_video_clips(video_paths, output_path):
    """Merge multiple video clips into one"""
    try:
        clips = [VideoFileClip(path) for path in video_paths]
        final_video = concatenate_videoclips(clips)
        final_video.write_videofile(output_path, codec='libx264')
        
        # Clean up
        for clip in clips:
            clip.close()
        final_video.close()
        
        return True
    except Exception as e:
        print(f"Error merging video clips: {e}")
        return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload_image', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return jsonify({'error': 'No file provided'}), 400
    
    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No file selected'}), 400
    
    if file and allowed_file(file.filename):
        filename = secure_filename(file.filename)
        unique_filename = f"{uuid.uuid4()}_{filename}"
        file_path = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
        file.save(file_path)
        
        # Generate video concept
        video_url = generate_concept_from_image(file_path)
        
        return jsonify({
            'success': True,
            'image_url': f'/uploads/{unique_filename}',
            'video_concept': video_url,
            'filename': unique_filename
        })
    
    return jsonify({'error': 'Invalid file type'}), 400

@app.route('/create_video', methods=['POST'])
def create_video():
    data = request.json
    image_path = data.get('image_path')
    concept = data.get('concept', '')
    text_overlay = data.get('text_overlay', '')
    music_file = data.get('music_file')
    logo_file = data.get('logo_file')
    
    if not image_path:
        return jsonify({'error': 'No image path provided'}), 400
    
    try:
        # Generate initial video
        video_filename = f"video_{uuid.uuid4()}.mp4"
        video_path = os.path.join(app.config['OUTPUT_FOLDER'], video_filename)
        
        # For demo purposes, use a sample video if API is not available
        if PIKA_API_KEY == 'your_pika_api_key_here':
            # Create a simple image-to-video simulation
            image_clip = ImageClip(image_path, duration=5).set_fps(24)
            image_clip.write_videofile(video_path)
            image_clip.close()
        else:
            # Use actual Pika Labs API
            video_url = generate_concept_from_image(image_path)
            if video_url:
                # Download the generated video
                response = requests.get(video_url)
                with open(video_path, 'wb') as f:
                    f.write(response.content)
            else:
                return jsonify({'error': 'Failed to generate video'}), 500
        
        # Apply modifications based on user choices
        final_video_path = video_path
        
        # Add text overlay if provided
        if text_overlay:
            text_video_path = os.path.join(app.config['OUTPUT_FOLDER'], f"text_{video_filename}")
            if add_text_overlay(video_path, text_overlay, text_video_path):
                final_video_path = text_video_path
        
        # Add logo if provided
        if logo_file:
            logo_video_path = os.path.join(app.config['OUTPUT_FOLDER'], f"logo_{video_filename}")
            if add_logo_overlay(final_video_path, logo_file, logo_video_path):
                final_video_path = logo_video_path
        
        # Add background music if provided
        if music_file:
            music_video_path = os.path.join(app.config['OUTPUT_FOLDER'], f"music_{video_filename}")
            if add_background_music(final_video_path, music_file, music_video_path):
                final_video_path = music_video_path
        
        return jsonify({
            'success': True,
            'video_url': f'/videos/{video_filename}',
            'download_url': f'/download/{video_filename}'
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/merge_videos', methods=['POST'])
def merge_videos():
    data = request.json
    video_paths = data.get('video_paths', [])
    
    if len(video_paths) < 2:
        return jsonify({'error': 'At least 2 videos required'}), 400
    
    try:
        merged_filename = f"merged_{uuid.uuid4()}.mp4"
        merged_path = os.path.join(app.config['OUTPUT_FOLDER'], merged_filename)
        
        # Convert relative paths to full paths
        full_paths = [os.path.join(app.config['OUTPUT_FOLDER'], path) for path in video_paths]
        
        if merge_video_clips(full_paths, merged_path):
            return jsonify({
                'success': True,
                'video_url': f'/videos/{merged_filename}',
                'download_url': f'/download/{merged_filename}'
            })
        else:
            return jsonify({'error': 'Failed to merge videos'}), 500
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/uploads/<filename>')
def uploaded_file(filename):
    return send_file(os.path.join(app.config['UPLOAD_FOLDER'], filename))

@app.route('/videos/<filename>')
def video_file(filename):
    return send_file(os.path.join(app.config['OUTPUT_FOLDER'], filename))

@app.route('/download/<filename>')
def download_file(filename):
    return send_file(os.path.join(app.config['OUTPUT_FOLDER'], filename), as_attachment=True)

@app.route('/get_audio_files')
def get_audio_files():
    """Get list of available background music files"""
    audio_files = []
    for filename in os.listdir(app.config['AUDIO_FOLDER']):
        if filename.lower().endswith(('.mp3', '.wav')):
            audio_files.append({
                'filename': filename,
                'url': f'/static/audio/{filename}'
            })
    return jsonify(audio_files)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)