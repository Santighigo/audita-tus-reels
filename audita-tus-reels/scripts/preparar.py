#!/usr/bin/env python3
"""Prepara los videos para auditarlos: cuadros, cortes, pausas y transcripción.

Uso:  python3 audita-tus-reels/scripts/preparar.py [carpeta del proyecto]

Lee mios/ y referentes/ y escribe en resultado/:
  <grupo>/<video>/cuadros.jpg     un cuadro cada 2 segundos, con el segundo escrito al lado en datos.json
  <grupo>/<video>/comienzo.jpg    segundos 0, 0,5, 1, 1,5, 2 y 3
  <grupo>/<video>/datos.json      duración, cambios de plano, pausas y lo que se dice, con su segundo
  comienzos_<grupo>.jpg           el segundo 1,5 de todos los videos, lado a lado
Necesita ffmpeg. Para transcribir, faster-whisper (pip install faster-whisper); sin él, sigue igual y lo avisa.
"""
import json, math, re, shutil, subprocess, sys
from pathlib import Path

RAIZ = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
SALIDA = RAIZ / "resultado"
VIDEOS = {".mp4", ".mov", ".m4v", ".webm", ".mkv"}
CADA = 2          # segundos entre cuadros
COLUMNAS = 6


def ff(*args):
    return subprocess.run(["ffmpeg", "-hide_banner", "-y", *map(str, args)], capture_output=True, text=True, errors="replace")


def duracion(video):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)], capture_output=True, text=True)
    return float(r.stdout.strip() or 0)


def cuadro(video, segundo, destino, ancho=270):
    ff("-ss", f"{segundo:.2f}", "-i", video, "-frames:v", 1, "-vf", f"scale={ancho}:{ancho * 16 // 9}:force_original_aspect_ratio=decrease,pad={ancho}:{ancho * 16 // 9}:(ow-iw)/2:(oh-ih)/2", "-q:v", 3, destino)
    return destino.exists()


def hoja(imagenes, destino, columnas=COLUMNAS):
    """Pega las imágenes en una grilla, en orden."""
    if not imagenes:
        return
    tmp = destino.parent / f".{destino.stem}"
    tmp.mkdir(parents=True, exist_ok=True)
    for i, im in enumerate(imagenes):
        shutil.copy(im, tmp / f"{i:04d}.jpg")
    filas = math.ceil(len(imagenes) / columnas)
    ff("-framerate", 1, "-i", tmp / "%04d.jpg", "-vf", f"tile={min(columnas, len(imagenes))}x{filas}:padding=8:color=white", "-frames:v", 1, "-q:v", 3, destino)
    shutil.rmtree(tmp)


def cortes(video):
    """Cambios de plano que se notan. Un corte entre dos tomas casi iguales puede no aparecer."""
    r = ff("-i", video, "-vf", "select='gt(scene,0.2)',showinfo", "-an", "-f", "null", "-")
    return [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", r.stderr)]


def pausas(video):
    r = ff("-i", video, "-af", "silencedetect=n=-35dB:d=0.4", "-vn", "-f", "null", "-")
    ini = re.findall(r"silence_start: (-?[\d.]+)", r.stderr)
    fin = re.findall(r"silence_end: ([\d.]+)", r.stderr)
    return [[round(max(0, float(a)), 2), round(float(b), 2)] for a, b in zip(ini, fin)]


def audio(video):
    """El sonido como lo espera Whisper, o None si el video no tiene."""
    import numpy as np
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32) if r.stdout else None


def cargar_whisper():
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("AVISO: falta faster-whisper, no hay transcripción (pip install faster-whisper)")
        return None
    return WhisperModel("small", device="cpu", compute_type="int8")


def main():
    if not (shutil.which("ffmpeg") and shutil.which("ffprobe")):
        sys.exit("Falta ffmpeg. En Mac: brew install ffmpeg. En Windows: winget install ffmpeg. En Linux: apt install ffmpeg.")
    grupos = {g: sorted(v for v in (RAIZ / g).glob("*") if v.suffix.lower() in VIDEOS) for g in ("mios", "referentes")}
    if not any(grupos.values()):
        sys.exit("No hay videos en mios/ ni en referentes/.")
    modelo = cargar_whisper()
    for grupo, videos in grupos.items():
        comienzos = []
        for video in videos:
            d = SALIDA / grupo / video.stem
            tmp = d / ".tmp"
            tmp.mkdir(parents=True, exist_ok=True)
            largo = duracion(video)
            tiempos = [t for t in range(0, max(1, math.ceil(largo)), CADA) if t < largo]
            hoja([p for t in tiempos if cuadro(video, t, p := tmp / f"c{t:04d}.jpg")], d / "cuadros.jpg")
            hoja([p for t in (0, .5, 1, 1.5, 2, 3) if t < largo and cuadro(video, t, p := tmp / f"i{int(t * 10):03d}.jpg")], d / "comienzo.jpg")
            if (tmp / "i015.jpg").exists():
                shutil.copy(tmp / "i015.jpg", d / "segundo_1_5.jpg")
                comienzos.append(d / "segundo_1_5.jpg")
            shutil.rmtree(tmp)
            c = cortes(video)
            texto = None
            sonido = audio(video) if modelo else None
            if sonido is not None:
                partes, _ = modelo.transcribe(sonido, vad_filter=True)
                texto = [{"desde": round(p.start, 1), "hasta": round(p.end, 1), "texto": p.text.strip()} for p in partes]
            datos = dict(archivo=video.name, duracion=round(largo, 1), segundos_de_cuadros=tiempos, cortes=c,
                         cortes_primeros_3s=sum(t <= 3 for t in c), pausas=pausas(video), transcripcion=texto)
            (d / "datos.json").write_text(json.dumps(datos, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"{grupo}/{video.name}: {largo:.0f} s, {len(c)} cortes, {'sin transcripción' if texto is None else str(len(texto)) + ' frases'}")
        hoja(comienzos, SALIDA / f"comienzos_{grupo}.jpg")
    print(f"Listo: {SALIDA}")


if __name__ == "__main__":
    main()
