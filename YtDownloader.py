import yt_dlp

def descargar_video(url):
    # Usamos una ruta genérica que funciona para cualquier usuario
    ruta_descargas = r"C:\Users\Admin\Downloads\%(title)s.%(ext)s"

    ydl_opts = {
        # Intentar descargar el mejor formato disponible
        'format': 'best', 
        'outtmpl': ruta_descargas,
        # OPCIONES ANTIBLOQUEO:
        # Simulamos ser un cliente de Android para evitar el error 403 y SABR
        'extractor_args': {
            'youtube': {
                'player_client': ['android', 'web'],
            }
        },
        'nocheckcertificate': True,
        'ignoreerrors': False,
        'logtostderr': False,
        'quiet': False,
        'no_warnings': False,
        'default_search': 'auto',
        'source_address': '0.0.0.0'
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Iniciando descarga segura para: {url}")
            ydl.download([url])
            print("\n✅ ¡Logrado! Video descargado en Descargas.")
            
    except Exception as e:
        print(f"❌ Error: {e}")
        print("\nSi el error persiste, escribe: pip install -U yt-dlp")

if __name__ == "__main__":
    enlace = input("Pega el enlace de YouTube aquí: ")
    descargar_video(enlace)