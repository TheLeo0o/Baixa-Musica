import tkinter as tk
from tkinter import filedialog
from pytubefix import YouTube
from pytubefix import Playlist
from pytubefix.cli import on_progress
import os

root = tk.Tk()
root.withdraw()
root.attributes('-topmost', True)

url = input("\nLink: ")
pasta_destino = filedialog.askdirectory(title="Escolha uma Pasta:")

if pasta_destino:
    if not os.path.exists(pasta_destino):
        os.makedirs(pasta_destino)

    def baixarMusica(yt, pasta_destino):
        ys = yt.streams.get_audio_only()
        ys.download(output_path=pasta_destino)
        print(f"Baixando: {yt.title}")
        print("Download Completo\n")

    def baixarVideo(yt, pasta_destino):
        ys = yt.streams.get_highest_resolution()
        ys.download(output_path=pasta_destino)
        print(f"Baixando: {yt.title}")
        print("Download Completo\n")

    def baixarPlaylist(url, pasta_destino):
        pl = Playlist(url)
        print(f"Baixando playlist: {pl.title}\n")
        for video in pl.videos:
            try:
                yt = YouTube(video.watch_url, on_progress_callback=on_progress)
                print(f"Baixando: {yt.title}")
                ys = yt.streams.get_audio_only()
                ys.download(output_path=pasta_destino)
                print("Download completo\n")
            except Exception as e:
                print(f"Erro ao baixar {video.title}: {e}\n")

    pergunta_basica = input(
        "Audio, Vídeo ou Playlist? \n"
        "1 - Áudio\n"
        "2 - Vídeo\n"
        "3 - Playlist (áudios)\n>>> "
    )

    if pergunta_basica == '1':
        yt = YouTube(url, on_progress_callback=on_progress)
        print(f"Selecionado áudio: {yt.title}\n")
        baixarMusica(yt, pasta_destino)

    elif pergunta_basica == '2':
        yt = YouTube(url, on_progress_callback=on_progress)
        print(f"Selecionado vídeo: {yt.title}\n")
        baixarVideo(yt, pasta_destino)

    elif pergunta_basica == '3':
        baixarPlaylist(url, pasta_destino)

    else:
        print("Opção inválida.")

else:
    print("Nenhuma pasta foi selecionada")
