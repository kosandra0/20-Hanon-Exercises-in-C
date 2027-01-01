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

## Practice with your piano

Connect a digital piano or keyboard with a USB cable, open an exercise, and press **Connect piano**. Your browser asks for permission once.

- **It waits for you.** The next key lights up with its finger number. A right note turns green and moves on. A wrong note turns red, and the page tells you which key and finger to use.
- **Right hand, left hand or both hands**, for the whole exercise or one measure on repeat.
- **Piano sound** from the page. Turn it off if your piano makes its own sound.
- **Results:** how many notes were right the first time, your speed, and the measures to practice again. Your best results stay in your own browser.

It works in Chrome and Edge on a computer. Without a piano, you can tap the keys on the screen.

## Files

| Path | What it is |
|---|---|
| `index.html` | The whole website. It works offline with the `videos` and `sound` folders next to it. |
| `videos/Hanon 01.mp4` to `Hanon 20.mp4` | The 20 practice videos. |
| `sound/piano.js` | The piano sounds for the practice part. |
| `source/hanon.json` | The notes, fingers and remarks for all 20 exercises. |
| `source/page.py` | Builds the page from `hanon.json`, `practice.css` and `practice.js`. |
| `source/practice.js`, `source/practice.css` | The practice part. |
| `source/video.py` | Makes the videos. It needs ffmpeg, Python with numpy and Pillow, and a folder of piano samples (not included). |
| `source/check.py` | Checks the videos against `hanon.json`. |

## Running the scripts

```
python source/page.py
python source/video.py "<piano samples folder>" <work folder> [numbers]
python source/check.py [numbers]
```

`page.py` writes `Hanon-Exercises in C.html` one folder up from `source/`. It is published here as `index.html`. `video.py` writes the videos to `videos/`.

## Notes on the music

- Each exercise is played once in the videos. Hanon's sheets repeat it, and the site's repeat button lets you loop one measure instead.
- Exercises 1 and 12 use a low B in one measure, one key below a 61-key keyboard. The site marks this note.
- In a few places the printed sheets contain misprints, or fingers that would make the hand cross over. These are corrected on the site, and the site explains each one.

## Credits

- Exercises: C. L. Hanon, *The Virtuoso Pianist*, Part I (1873), public domain.
- Note and finger data checked against a scanned edition, and a digital draft from the Mutopia Project edition by Steve Taylor and Javier Ruiz-Alma, licensed under CC BY-SA 4.0.
- Piano sound: Salamander Grand Piano by Alexander Holm, CC BY 3.0. The sounds in `sound/piano.js` are shortened and converted to mono.
