import customtkinter as ctk
from pytubefix import YouTube

# configurações visuais

# função baixar vídeo
def baixar():
    link_youtube = link.get()
    yt = YouTube (link_youtube)
    # Baixar resolução padrão
    yt.streams.first().download()
    status.configure(text='Download concluído')


# criação da janela
janela = ctk.CTk()
janela.geometry('600x400')
janela.title('Download de Vídeos do Youtube')

# icone da janela
janela.iconbitmap('youtube.ico')

# Elementos da tela
# Label Título
titulo = ctk.CTkLabel(janela, text='Download de Vídeos do Youtube')
titulo.pack(pady=20)

link = ctk.CTkEntry(janela, placeholder_text='Insira o link desejado')
link.pack(pady=20)

download = ctk.CTkButton(janela, 
                         text="Download", 
                         command=baixar)
download.pack(pady=20)

status = ctk.CTkLabel(janela, text='')
status.pack(pady=20)

# loop para geração da janela
janela.mainloop()
