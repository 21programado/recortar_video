import os
import yt_dlp
from moviepy import VideoFileClip, concatenate_videoclips

# --- CONFIGURACIÓN ---
url = "https://youtu.be/8DirCORGnms?si=iuby5sMZvyYh6ywJ"
video_descargado = "temp_video_completo.mp4"
video_salida = "video_recortado_final.mp4"

# Define aquí tus fragmentos en formato ("MM:SS", "MM:SS") o ("HH:MM:SS", "HH:MM:SS")
rangos = [
    ("01:33", "02:12"),  # Fragmento 1: 
    ("02:39", "04:48"),  # Fragmento 2: 
    ("05:01", "06:11"),  # Fragmento 3:  
]

# --- 1. DESCARGAR EL VIDEO ---
print("Descargando video original...")
ydl_opts = {
    'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
    'outtmpl': video_descargado,
    'merge_output_format': 'mp4',
    'quiet': False,
}

with yt_dlp.YoutubeDL(ydl_opts) as ydl:
    ydl.download([url])

# --- 2. RECORTAR Y UNIR FRAGMENTOS ---
print("Recortando y uniendo fragmentos...")
video = VideoFileClip(video_descargado)
clips = []

for inicio, fin in rangos:
    # subclipped acepta directamente textos como "02:10" en MoviePy v2+
    clip = video.subclipped(inicio, fin)
    clips.append(clip)

video_final = concatenate_videoclips(clips)

# Exportar el resultado final
video_final.write_videofile(
    video_salida,
    codec="libx264",
    audio_codec="aac",
    temp_audiofile="temp-audio.m4a",
    remove_temp=True
)

# --- 3. LIMPIEZA ---
video.close()
video_final.close()
for c in clips:
    c.close()

# Opcional: borra el video completo de 10 minutos para no ocupar espacio
if os.path.exists(video_descargado):
    os.remove(video_descargado)

print(f"¡Listo! Video guardado como: {video_salida}")
