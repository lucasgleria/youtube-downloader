import pytube

link = input("URL aqui: ")

def download_video(link):
  yt = pytube.YouTube(link)
  yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first().download(output_path="Video-File From Youtuber Downloader by lleria")

def download_audio(link):
  yt = pytube.YouTube(link)
  yt.streams.filter(only_audio=True, file_extension='mp4').first().download(output_path="Audio-File From Youtuber Downloader by lleria")

download_video(link)
download_audio(link)

print(f"Vá até os arquivos e baixe o vídeo e o audio")
