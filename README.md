# Youtube-Downloader

Protótipo de baixador de vídeos e áudios em Python. Feito para estudo e uso pessoal.

## Arquivos

| Arquivo | O que é |
|---|---|
| `app.py` | App web (Flask) com páginas para YouTube (vídeo e áudio), Instagram (reel) e TikTok. |
| `mp4ok.py` | Versão web só do YouTube, com `send_file`. |
| `base.py` | Versão desktop em Kivy (campo de URL e botão). |
| `v1.py` | Primeira versão: script de linha de comando para um vídeo. |
| `templates/`, `static/` | Páginas HTML e CSS do app web. |

## Como rodar

```bash
pip install -r requirements.txt
python app.py
```

Abra `http://127.0.0.1:5000/index`. Os arquivos baixados vão para a pasta `downloads/`, que fica fora do git.

## Estado

Protótipo sem manutenção. Bibliotecas como `pytube` costumam quebrar quando o YouTube muda, e as partes de Instagram e TikTok (`app.py`) não foram validadas. Use só para conteúdo seu ou com permissão, respeitando os termos das plataformas e os direitos autorais.

---

Se este projeto te ajuda, você pode apoiar com um café: [buymeacoffee.com/lucasleria](https://buymeacoffee.com/lucasleria)
