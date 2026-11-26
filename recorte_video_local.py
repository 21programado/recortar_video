import os
from moviepy import VideoFileClip, concatenate_videoclips

# --- CONFIGURACIÓN ---
# Pon el nombre del archivo si está en la misma carpeta que este script,
# o la ruta completa (ej: r"C:\Users\Usuario\Videos\mi_video.mp4")
video_origen = "mi_video.mp4"
video_salida = "video_recortado_final.mp4"

# Define los fragmentos que quieres conservar en formato ("MM:SS", "MM:SS")
rangos = [
    ("00:15", "00:42"),  # Fragmento 1
    ("02:10", "02:35"),  # Fragmento 2
    ("05:00", "05:48"),  # Fragmento 3
]

# --- PROCESAMIENTO ---
if not os.path.exists(video_origen):
    print(f"Error: No se encontró el archivo '{video_origen}'. Revisa el nombre o la ruta.")
else:
    print("Cargando video y recortando fragmentos...")
    video = VideoFileClip(video_origen)
    clips = []

    for inicio, fin in rangos:
        clip = video.subclipped(inicio, fin)
        clips.append(clip)

    print("Uniendo fragmentos...")
    video_final = concatenate_videoclips(clips)

    # Exportar el nuevo video (el archivo original NO se modifica ni se borra)
    video_final.write_videofile(
        video_salida,
        codec="libx264",
        audio_codec="aac",
        preset="fast",
        temp_audiofile="temp-audio.m4a",
        remove_temp=True
    )

    # Cerrar recursos para liberar memoria
    video.close()
    video_final.close()
    for c in clips:
        c.close()

    print(f"¡Listo! Nuevo video guardado como: {video_salida}")
