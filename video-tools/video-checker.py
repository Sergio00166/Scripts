# Code by Sergio00166

from subprocess import run, PIPE
from os.path import basename
from glob import glob
from time import sleep as delay


def get_fps(path):
    cmd = [
        "ffprobe", "-v", "error",
        "-select_streams", "v:0",
        "-show_entries", "stream=avg_frame_rate",
        "-of", "csv=p=0",
        path
    ]
    out = run(cmd, stdout=PIPE, stderr=PIPE, text=True)
    num, den = out.stdout.strip().split("/")
    return float(num) / float(den)



def get_ffmpeg_log(path):
    cmd = [
        "ffprobe", "-v", "quiet",
        "-select_streams", "v", "-show_packets",
        "-show_entries", "packet=pts_time,dts_time,flags",
        "-of", "csv=p=0", path
    ]
    return run(cmd, stdout=PIPE, text=True).stdout.splitlines()


def check_corruption(path):
    expected_delta = (1 / get_fps(path)) * 1.5
    last_pts, gaps, corrupt, debug_text = None, 0, 0, []

    for line in get_ffmpeg_log(path):
        pts, dts, flags = line.split(",")

        # detect timestamp gaps (dropped frames)
        if last_pts is not None:
            delta = float(pts) - float(last_pts)
            if delta > expected_delta:
                gaps += 1
                debug_text.append(f"Dropped frame gap at {last_pts} → {pts}")

        last_pts = float(pts)

        # detect corrupted packets (flags contain 'K' for keyframe, 'D' for discard)
        if "D" in flags:
            corrupt += 1
            debug_text.append(f"Corrupted/discard packet at PTS={pts}")

    print(f"Summary: {basename(path)}")
    print(f"Dropped frame gaps: {gaps}")
    print(f"Corrupted packets: {corrupt}")

    if len(debug_text) > 0:
        print("\n".join(debug_text))
    print()


if __name__ == "__main__":
    path = input("Enter a path or pattern to analyze: ")
    print("\033cChecking files...\n")
    for x in glob(path): check_corruption(x)
    input("Finished . . .  ")

