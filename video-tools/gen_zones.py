# Code by Sergio00166

########################################
#            SETTINGS                   
########################################

pattern   = "*.mkv"
framerate = 24000 / 1001
base_crf  = 32

zone_map = {
    "Intro":   2,
    "Credits": 1
}


########################################
#            CODE                       
########################################

from subprocess import Popen, PIPE, run, DEVNULL
from json import loads as json_loads
from os.path import basename
from glob import glob


def ffmpeg_get_chapters(file_path):
    ffprobe_output = json_loads( run([
        "ffprobe", "-v", "quiet", "-show_entries",
        "chapters",  "-of", "json", file_path
    ], stdout=PIPE, stderr=DEVNULL).stdout.decode() )
    try:
        return {
            chapter["tags"].get("title", "Untitled").lower():
            [
                float(chapter["start_time"]),
                float(chapter["end_time"])
            ]
         for chapter in ffprobe_output["chapters"] }

    except: return {}


def main():
    for x in glob(pattern):
        filename, zones = ".".join(basename(x).split(".")[:-1]), []
        if not (chapters := ffmpeg_get_chapters(x)): continue

        for zone_name, offset in zone_map.items():
            if not (chapter := chapters.get(zone_name.lower())): continue
            zones.append(
                f"{int(chapter[0] * framerate)} {int(chapter[1] * framerate)}"
                f" svt-av1 --photon-noise 0 --crf {base_crf + offset}"
            )
        with open(f"{filename}-zones.txt", "w") as f: f.write("\n".join(zones))


if __name__ == "__main__": main()

 
