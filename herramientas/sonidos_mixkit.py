"""Efectos de sonido reales de Mixkit (https://mixkit.co/free-sound-effects/).

Licencia: Mixkit Sound Effects Free License (https://mixkit.co/license/#sfxFree).
Se pueden usar gratis en proyectos personales y comerciales, sin atribución obligatoria.
No se permite redistribuirlos sueltos, por eso los MP3 NO se suben al repo:
este script los descarga en herramientas/sonidos/ y build.py los mete dentro de index.html.

Uso:  python3 sonidos_mixkit.py            (descarga y recorta con ffmpeg)
      python3 sonidos_mixkit.py carpeta/   (usa MP3 ya descargados, nombrados <id>.mp3)
"""
import os, subprocess, sys, urllib.request

# Wah wah (trombón), grillos y aplausos siguen siendo los sintetizados de sonidos.py (a Damian le gustan).
# clave: (id de Mixkit, nombre en Mixkit, segundos a conservar, volumen relativo)
SONIDOS_MIXKIT = {
    # ---- mesa de sonidos ----
    "pedo":      (3050, "Cartoon strong fart", 3, 1.0),
    "payaso":    (715,  "Clown horn at circus", 3, 1.0),
    "silbato":   (395,  "Cartoon falling whistle", 3, 1.0),
    "bonk":      (746,  "Cartoon dazzle hit and birds", 3, 1.0),
    "abucheo":   (463,  "Crowd disappointment long boo", 4.5, 1.0),
    "risa":      (421,  "Evil dwarf laugh", 3, 1.0),
    "boing":     (2894, "Boing hit sound", 3, 1.0),
    "boom":      (2889, "Funny cartoon fast splat", 3, 1.0),
    "badum":     (2893, "Bad joke drums", 3, 1.0),
    "beso":      (2194, "Cartoon friendly kiss", 3, 1.0),
    "carcajada": (424,  "Crowd laugh", 4.5, 1.0),
    "grito":     (391,  "Falling male scream", 4, 1.0),
    "burla":     (107,  "Cartoon monkey mocking laugh", 3, 1.0),
    "ovacion":   (462,  "Huge crowd cheering victory", 5, 1.0),
    "pedorisa":  (3054, "Farting doubt male laugh", 3, 1.0),
    # ---- efectos automáticos del juego ----
    "correcta":  (344,  "Fairy cartoon success voice", 3, 1.0),
    "incorrecta": (2876, "Funny fail low tone", 3, 1.0),
    "redoble":   (566,  "Drum Roll", 2.3, 1.0),
    "victoria":  (555,  "Achievement win drums", 6, 1.0),
}
URL = "https://assets.mixkit.co/active_storage/sfx/{id}/{id}-preview.mp3"


def main():
    origen = sys.argv[1] if len(sys.argv) > 1 else None
    os.makedirs("sonidos", exist_ok=True)
    os.makedirs("sonidos/_orig", exist_ok=True)
    for clave, (mid, nombre, seg, _) in SONIDOS_MIXKIT.items():
        crudo = os.path.join(origen, f"{mid}.mp3") if origen else f"sonidos/_orig/{mid}.mp3"
        if not os.path.exists(crudo):
            print("descargando", mid, nombre)
            req = urllib.request.Request(URL.format(id=mid), headers={"User-Agent": "Mozilla/5.0"})
            open(crudo, "wb").write(urllib.request.urlopen(req, timeout=60).read())
        fade = min(0.6, seg / 4)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", crudo, "-t", str(seg),
                        "-af", f"afade=t=out:st={seg - fade}:d={fade},loudnorm=I=-16:TP=-1.5",
                        "-ac", "1", "-ar", "44100", "-b:a", "96k", f"sonidos/{clave}.mp3"], check=True)
        print("listo", clave, os.path.getsize(f"sonidos/{clave}.mp3"), "bytes")


if __name__ == "__main__":
    main()
