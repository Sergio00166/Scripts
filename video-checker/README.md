## 📄 Video Integrity Checker

A small Python script that checks video files for **dropped-frame gaps** and **corrupted/discarded packets** using `ffprobe`. It prints a short summary for each file you scan.

---

## 🔧 Requirements
- Python 3  
- FFmpeg installed (`ffprobe` must be available in your PATH)

---

## ▶️ How to Use

```bash

python check_videos.py
```

3. When prompted, enter a file path or a pattern, for example:

```
/videos/*.mp4
```

4. The script will scan each matching file and show a summary.

---

## 📝 Example Output

```
Summary: sample.mp4
Dropped frame gaps: 2
Corrupted packets: 1
Dropped frame gap at 12.345 → 12.375
Corrupted/discard packet at PTS=15.000
```

---

## 📌 Notes
- Works with any video format supported by FFmpeg.
- Patterns like `*` or full paths are accepted.
- Output is printed directly to the terminal.

---
