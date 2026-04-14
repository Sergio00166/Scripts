
file = open("batch.ps1", "w")

for x in range(1, 14):
   idx = f'0{x}' if x < 10 else str(x)
   cmd = f'' # Mkvmerge command here
   file.write(cmd + "\n")
    
file.close()
exit(0)

    