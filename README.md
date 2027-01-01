# 20 Hanon Exercises in C

Practice site for the 20 Hanon exercises in C from *The Virtuoso Pianist, Part I* (C. L. Hanon, 1873), for players who read letter notes rather than sheet music.

**Live site:** https://kosandra0.github.io/20-Hanon-Exercises-in-C/

## What is on the site

- **Letter notes for both hands**, with the finger number for every note, grouped by measure. Go up and come down are shown separately.
- **A picture of each pattern**, going up and coming down, with letters and finger numbers.
- **A video for each exercise** at 50 beats per minute, 30 frames per second, with piano sound, a count-in and falling notes. The notes that are played light up the keys, and the current measure is highlighted in the letter notes.
- **A player bar** with play and pause, previous and next measure, a position bar, repeat measure, volume and full screen. Speed goes from 0.5x to 4x.
- **Keyboard shortcuts:** space to play or pause, left and right arrows to move by measure, M for sound, F for full screen.
- **Mark as learned** for each exercise. Your marks are saved in your own browser only.
- **Print view** for the letter notes.

## Files

| Path | What it is |
|---|---|
| `index.html` | The whole website. It works offline once the videos are next to it. |
| `videos/Hanon 01.mp4` to `Hanon 20.mp4` | The 20 practice videos. |
| `source/hanon.json` | The notes, fingers and remarks for all 20 exercises. |
| `source/page.py` | Builds `index.html` from `hanon.json`. |
| `source/video.py` | Makes the videos. It needs ffmpeg, Python with numpy and Pillow, and a folder of piano samples (not included). |
| `source/check.py` | Checks the videos against `hanon.json`. |

## Running the scripts

```
python source/page.py
python source/video.py "<piano samples folder>" <work folder> [numbers]
python source/check.py [numbers]
```

`page.py` writes `index.html` one folder up from `source/`. `video.py` writes the videos to `videos/`.

## Notes on the music

- Each exercise is played once in the videos. Hanon's sheets repeat it, and the site's repeat button lets you loop one measure instead.
- Exercises 1 and 12 use a low B in one measure, one key below a 61-key keyboard. The site marks this note.
- In a few places the printed sheets contain misprints, or fingers that would make the hand cross over. These are corrected on the site, and the site explains each one.

## Credits

- Exercises: C. L. Hanon, *The Virtuoso Pianist*, Part I (1873), public domain.
- Note and finger data checked against a scanned edition, and a digital draft from the Mutopia Project edition by Steve Taylor and Javier Ruiz-Alma, licensed under CC BY-SA 4.0.
- Piano sound: Salamander Grand Piano samples, used by the scripts only; the samples are not included in this repository.
