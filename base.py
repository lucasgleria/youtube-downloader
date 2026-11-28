import pytube
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class YouTubeDownloaderApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical')

        self.url_input = TextInput(hint_text='URL do vídeo')
        self.layout.add_widget(self.url_input)

        self.download_video_button = Button(text='Baixar Video')
        self.download_video_button.bind(on_release=self.download_video)
        self.layout.add_widget(self.download_video_button)

        self.download_audio_button = Button(text='Baixar Audio')
        self.download_audio_button.bind(on_release=self.download_audio)
        self.layout.add_widget(self.download_audio_button)

        self.clear_button = Button(text='Limpar')
        self.clear_button.bind(on_release=self.clear_input)
        self.layout.add_widget(self.clear_button)

        self.message_label = Label()
        self.layout.add_widget(self.message_label)

        return self.layout

    def download_video(self, instance):
        link = self.url_input.text
        if link:
            try:
                yt = pytube.YouTube(link)
                yt.streams.filter(progressive=True, file_extension='mp4').order_by('resolution').desc().first().download(output_path="Video-File From Youtuber Downloader by lleria")
                self.message_label.text = 'Download bem sucedido'
            except pytube.exceptions.RegexMatchError:
                self.message_label.text = 'ERRO: Link inválido'
            except pytube.exceptions.ExtractError:
                self.message_label.text = 'ERRO: Não foi possível extrair o vídeo'
            except pytube.exceptions.DownloadError:
                self.message_label.text = 'ERRO: Não foi possível baixar o vídeo'
        else:
            self.message_label.text = 'ERRO: URL não fornecida'

    def download_audio(self, instance):
        link = self.url_input.text
        if link:
            try:
                yt = pytube.YouTube(link)
                yt.streams.filter(only_audio=True, file_extension='mp4').first().download(output_path="Audio-File From Youtuber Downloader by lleria")
                self.message_label.text = 'Download de áudio bem sucedido'
            except pytube.exceptions.RegexMatchError:
                self.message_label.text = 'ERRO: Link inválido'
            except pytube.exceptions.ExtractError:
                self.message_label.text = 'ERRO: Não foi possível extrair o áudio'
            except pytube.exceptions.DownloadError:
                self.message_label.text = 'ERRO: Não foi possível baixar o áudio'
        else:
            self.message_label.text = 'ERRO: URL não fornecida'

    def clear_input(self, instance):
        self.url_input.text = ''  # Limpa o conteúdo do TextInput

if __name__ == '__main__':
    YouTubeDownloaderApp().run()
