from flask import Flask, render_template, request, send_file
import os
import pytube

app = Flask(__name__)

DOWNLOAD_FOLDER = os.path.join(os.getcwd(), 'downloads')
app.config['DOWNLOAD_FOLDER'] = DOWNLOAD_FOLDER

@app.route('/')
def index():
    return render_template('index.html')

import uuid  # Importa o módulo uuid para gerar identificadores únicos universais

def generate_unique_filename(extension='mp4'):
    return str(uuid.uuid4()) + f'.{extension}'

@app.route('/download', methods=['POST'])
def download():
    link = request.form['url']
    video_path = download_video(link)
    audio_path = download_audio(link)
    return render_template('download.html', video_path=video_path, audio_path=audio_path)

def download_video(link):
    yt = pytube.YouTube(link)
    video_stream = yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first()
    video_path = os.path.join(app.config['DOWNLOAD_FOLDER'], generate_unique_filename())
    video_stream.download(output_path=app.config['DOWNLOAD_FOLDER'])
    return video_path

def download_audio(link):
    yt = pytube.YouTube(link)
    audio_stream = yt.streams.filter(only_audio=True, file_extension='mp4').first()
    audio_path = os.path.join(app.config['DOWNLOAD_FOLDER'], generate_unique_filename())
    audio_stream.download(output_path=app.config['DOWNLOAD_FOLDER'])
    return audio_path

from flask import abort

@app.route('/get_video')
def get_video():
    video_path = os.path.join(app.config['DOWNLOAD_FOLDER'], 'video.mp4')
    if not os.path.exists(video_path):
        abort(404)  # Retorna um erro 404 se o arquivo não existir
    return send_file(video_path, as_attachment=True)

@app.route('/get_audio')
def get_audio():
    audio_path = os.path.join(app.config['DOWNLOAD_FOLDER'], 'audio.mp4')
    if not os.path.exists(audio_path):
        abort(404)  # Retorna um erro 404 se o arquivo não existir
    return send_file(audio_path, as_attachment=True)

if __name__ == '__main__':
    app.run(debug=True)
