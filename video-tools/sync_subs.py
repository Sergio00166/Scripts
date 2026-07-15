# Base settings

subtitles = "D:/source"
references = "Y:/JoJo's Bluray/S05"
tmp_path = "D:/tmp"
alass_path = "D:/alass-cli.exe"
reference_index = 0
items = 38
subs_count = 32


""" BEGIN PROGRAM """

file = open("sync.ps1","w")

file.write(f'mkdir "{tmp_path}/source"\n')
file.write(f'mkdir "{tmp_path}/synced"\n')
file.write(f'mkdir "{tmp_path}/reference"\n')


for x in range(1, items + 1):
    idx = f'0{x}' if x < 10 else str(x)
    cmd = f'ffmpeg -i "{references}/{idx}.mkv" -map 0:s:{reference_index} -c copy "{tmp_path}/reference/{idx}.ass"'
    file.write(cmd + "\n")


for x in range(1, items + 1):
    idx = f'0{x}' if x < 10 else str(x)
    file.write(f'mkdir "{tmp_path}/source/{idx}"\n')

    for sub in range(0, subs_count):
        cmd = f'ffmpeg -i "{subtitles}/{idx}.mkv" -map 0:s:{sub} -c copy "{tmp_path}/source/{idx}/{sub}.ass"'
        file.write(cmd + "\n")


for x in range(1, items + 1):
    idx = f'0{x}' if x < 10 else str(x)
    file.write(f'mkdir "{tmp_path}/synced/{idx}"\n')

    for sub in range(0, subs_count):
        cmd = f'{alass_path} "{tmp_path}/reference/{idx}.ass" "{tmp_path}/source/{idx}/{sub}.ass" "{tmp_path}/synced/{idx}/{sub}.ass" --no-split'
        file.write(cmd + "\n")


file.close()


 
