from flask import Flask, render_template, request
import os
import pytube
import instaloader
from tiktokapi import TikTokApi

app = Flask(__name__)

DOWNLOAD_FOLDER = os.path.join(os.getcwd(), 'downloads')

if not os.path.exists(DOWNLOAD_FOLDER):
    os.makedirs(DOWNLOAD_FOLDER)

app.config['DOWNLOAD_FOLDER'] = DOWNLOAD_FOLDER

@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/insta')
def insta():
    return render_template('insta.html')

@app.route('/tiktok')
def tiktok():
    return render_template('tiktok.html')

import uuid

def generate_unique_filename(extension='mp4'):
    return str(uuid.uuid4()) + f'.{extension}'

@app.route('/download', methods=['POST'])
def download():
    link = request.form['url']
    download_type = request.form.get('download-type')

    if download_type == 'video':
        file_path = download_video(link)
    elif download_type == 'audio':
        file_path = download_audio(link)
    elif download_type == 'insta_reel':
        file_path = download_insta_reel(link)
    elif download_type == 'tiktok_video':
        file_path = download_tiktok_video(link)
    else:
        return "Tipo de download inválido"

    return render_template('download.html', file_path=file_path)

def download_video(link):
    yt = pytube.YouTube(link)
    video_stream = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first()
    file_path = os.path.join(app.config['DOWNLOAD_FOLDER'], generate_unique_filename())
    video_stream.download(output_path=app.config['DOWNLOAD_FOLDER'])
    return file_path

def download_audio(link):
    yt = pytube.YouTube(link)
    audio_stream = yt.streams.filter(only_audio=True, file_extension='mp4').first()
    file_path = os.path.join(app.config['DOWNLOAD_FOLDER'], generate_unique_filename())
    audio_stream.download(output_path=app.config['DOWNLOAD_FOLDER'])
    return file_path

def download_insta_reel(link):
    # Use instaloader to download Instagram reels
    L = instaloader.Instaloader()
    shortcode = link.split('/')[-1]
    try:
        post = instaloader.Post.from_shortcode(L.context, shortcode)
        file_path = os.path.join(app.config['DOWNLOAD_FOLDER'], generate_unique_filename())
        L.download_post(post, target=file_path)
        return file_path
    except instaloader.exceptions.InstaloaderException as e:
        return f"Erro ao baixar o reel do Instagram: {str(e)}"

def download_tiktok_video(link):
    try:
        api = TikTokApi()
        tiktok_data = api.get_video_by_url(link, return_bytes=1)
        file_path = os.path.join(app.config['DOWNLOAD_FOLDER'], generate_unique_filename())
        with open(file_path, 'wb') as f:
            f.write(tiktok_data)
        return file_path
    except Exception as e:
        return f"Erro ao baixar o vídeo do TikTok: {str(e)}"
    
app.static_folder = 'static'

if __name__ == '__main__':
    app.run(debug=True)
