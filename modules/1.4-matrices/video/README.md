# Module 1.4 explainer video

A 3 min 47 s, 1920×1080, 30 fps explainer in the A(rl)I-math chalk-on-glass style. Arli Bru presents in her cloned voice, opening on camera and narrating animated graphics for the rest.

**Watch or download:** [Module 1.4 Matrices - Arli Bru.mp4](https://d2ol7oe51mr4n9.cloudfront.net/user_3EolX9F2UAt6xgoU7HbryvfmBGS/9f5ce60e-61e8-4508-8b8d-b18c9ee09547.mp4) (25 MB, also in the Higgsfield library as media `9f5ce60e-61e8-4508-8b8d-b18c9ee09547`).

## Structure

| Part | Length | What's on screen |
| --- | --- | --- |
| Intro | 21 s | Arli on camera at the glass board (Higgsfield Intone, 720p, lip-synced to block 01), name caption |
| Title card | 3.5 s | "Matrices: machines that move space" |
| Chapter 1 · Two arrows tell the whole story | blocks 02–04 | Basis arrows, the matrix columns, the grid transforming |
| Chapter 2 · Follow the recipe | blocks 05–07 | v = (2, 1) built tip to tail, landing at (5, 3) |
| Chapter 3 · Rows and dot products | blocks 08–10 | Row view of Av; columns vs rows |
| Chapter 4 · Order matters | blocks 11–13 | Shear-then-rotate vs rotate-then-shear; RS ≠ SR |
| Chapter 5 · The determinant | blocks 14–16 | Area scaling, det = 6 / 1 / 1, det = 0 collapse |
| Demo · Check it in code | blocks 17–19 | NumPy lines and their outputs |
| Chapter 6 · Why ML cares | blocks 20–22 | Wx + b; W separating two classes |
| Outro | block 25 | Recap with Arli's portrait |
| End card | 4 s | Next: Eigenvectors · @arliworld |

Every chapter scene shows Arli's portrait card, the chapter title and burnt-in captions.

## Narration (Seed Audio, voice clone `3fc5afe3-7688-479a-903e-2ba690e72d27`, speech rate +15)

| Block | Spoken line |
| --- | --- |
| 01 | Hello, gorgeous minds, Arli Bru here. Most people meet a matrix as a grid of numbers, a spreadsheet with ideas above its station. Today we fix that. A matrix is not a noun, it is a verb: it takes every arrow in space and moves it. |
| 02 | Here is the trick that makes it easy. In the flat plane, every arrow is built from two basic arrows: e one, one step right, and e two, one step up. |
| 03 | So if I tell you where a machine sends e one and e two, you know where it sends everything. And that is exactly what a matrix writes down. |
| 04 | Column one is where e one lands. Column two is where e two lands. Watch the whole grid follow them. |
| 05 | Take the vector two, one. That means two steps of e one, and one step of e two. |
| 06 | The machine moved e one to one, two, and e two to three, minus one. So our vector goes to two lots of one, two, plus one lot of three, minus one. |
| 07 | That lands at five, three. Same recipe, new ingredients. That is all a matrix times a vector means. |
| 08 | You can get the same answer the way school taught you: take each row of the matrix, and dot it with the vector. |
| 09 | Row one, one, three, dotted with two, one, gives five. Row two, two, minus one, dotted with two, one, gives three. Module one point two, working for you. |
| 10 | Columns tell you what the machine does to space. Rows tell you how to compute it fast. |
| 11 | Now stack two machines. A times B means: do B first, then A. You read it right to left, like a function. |
| 12 | Shear first, then rotate, and e one ends up pointing straight up. Rotate first, then shear, and it ends up pointing up and to the right. |
| 13 | Different answers. Order matters, just like socks and shoes. |
| 14 | Draw the little square made by e one and e two. After the machine, it becomes a parallelogram, and its area is the determinant. |
| 15 | A stretch by two and three scales every area by six. A rotation or a shear keeps area exactly the same: determinant one. |
| 16 | And if the determinant is zero, the whole plane gets squashed onto a line. Information is gone, and no machine can bring it back. |
| 17 | Let's check all of it in code. A few lines of NumPy. |
| 18 | A times v gives five, three. The column view and the row view agree, and R S and S R come out as different matrices. |
| 19 | And the squash matrix has determinant zero, exactly as promised. |
| 20 | So why does machine learning care? Every dense layer in a neural network is W x plus b. |
| 21 | The weight matrix W is a machine that moves your data into a new space, where the next layer finds the pattern easier to see. |
| 22 | Training is just learning which machine to build. |
| 25 | So remember: a matrix is a verb. Read its columns, follow the recipe, and keep an eye on the determinant. Next time, we find the special arrows a machine stretches but never turns: eigenvectors. See you there, gorgeous minds. |

## Higgsfield assets

| Asset | ID |
| --- | --- |
| Intro talking head (Intone, 720p) | job `d778d8f9-7fce-4292-9977-5e35eead9756` |
| Character image for the intro | anchor `e7449e03-6df9-44f1-9c68-a4b696e40599` |
| Portrait card | anchor `f8686e6b-c392-4401-874b-dc06315ad8a4` |
| Narration block 01 (intro) | job `3f3afe41-fa47-4862-ba1a-c03fc3979edf` |

Credits spent: about 175 (147 for the intro, about 25 for narration).

## How it was built

Rendering ran in the Higgsfield cloud sandbox (Python, cairocffi, ffmpeg).

1. **Narration:** each block was generated as its own clip. Pauses longer than 0.5 s were shortened to 0.35 s: `silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.08:stop_periods=-1:stop_duration=0.5:stop_threshold=-55dB:stop_silence=0.35`. The clips are saved as `t02.wav`–`t22.wav` and `t25.wav`.
2. **Timings:** each scene lasts as long as its clip plus 0.5 s (outro plus 0.8 s). The title card is 3.5 s and the end card 4 s. These go into `durations.json`, and the scene order into `order.json`: intro, title, 02–22, outro, end.
3. **Graphics:** `python3 render.py assets out title 02 03 … 22 outro end lower` renders each scene to its own MP4 plus the name caption. `python3 boardpatch.py` draws the panel that covers the Module 1.1 board text in the intro clip.
4. **Assembly:** `python3 assemble.py` joins everything with the narration.
5. **Loudness:** a two-pass `loudnorm` brings the audio to −16 LUFS (I), −1.5 dBTP.

`render.py <assets> <out> 07:7.5` writes a still of scene 07 at 7.5 s, which is how the frames were checked.
