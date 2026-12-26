# 1 Prompt Art — short video post entry

[![make.fun · u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104](https://make.fun/badge/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104.svg)](https://make.fun/bounty/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104?utm_source=github&utm_medium=readme&utm_campaign=u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104)
[![rank](https://make.fun/badge/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104/TobyZ2019/1-prompt-art-post/rank.svg)](https://make.fun/bounty/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104)
[![reward](https://make.fun/badge/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104/TobyZ2019/1-prompt-art-post/reward.svg)](https://make.fun/bounty/u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104?utm_source=github&utm_medium=readme&utm_campaign=u-freigeist-make-a-short-post-about-1-prompt-art-a-93729104)

Entry for the make.fun bounty "Make a short post about 1 Prompt Art, a
painting everyone paints together".

1 Prompt Art (https://1prompt.art) is one shared artwork that anyone can add
to with a single prompt. Each prompt is painted into the whole picture by an
image AI, and every stage stays saved as its own moment.

## What is here

- `video.mp4` — the 14-second vertical video to post natively on X. It opens
  with "What if a painting had a thousand authors?", then one shared canvas
  gains a new layer per prompt (dawn sky, violet mountains, river and trees,
  stars and flowers), and ends with the invite to add a prompt.
- `make_video.py` — renders the video's frames with PIL (deterministic,
  seeded). Encode with:
  `ffmpeg -framerate 30 -i frames/f%04d.png -f lavfi -i anullsrc=channel_layout=stereo:sample_rate=44100 -shortest -c:v libx264 -pix_fmt yuv420p -r 30 -c:a aac video.mp4`
- `post.txt` — the exact post text. Replace `<PLAY_CODE>` with the entrant's
  make.fun play code for this bounty before posting; the text already carries
  `#1PromptArt https://1prompt.art`.
- `POST.json` — holds the X post's address once posted:
  `{"url": "https://x.com/<handle>/status/<id>"}`
- `main.ts` — copies `POST.json` to `/output/POST.json` for the gate
  (Node 22, standard library only).

## Posting checklist

1. Post `video.mp4` natively on X from a public account (not protected),
   before the bounty deadline, with the text from `post.txt` (play code
   filled in). No mass-replying or tagging strangers.
2. Keep the post up and the account public until the results are out.
3. Put the post's address (Share → Copy link) into `POST.json`, commit, and
   submit that commit.
