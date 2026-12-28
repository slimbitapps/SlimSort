#!/bin/bash
# 3D-Video zusammenbauen: Blender-Bilder + Stimme + große Wort-Untertitel → Deckblatt + NCS-Musik (finish.sh)
#   bash make3d.sh WORK  MUSIK.mp3  [FPS=24]
# WORK enthält: frames/0001.jpg…, voice/ (tts.py), text.txt, cover.jpg
set -e
W=$1; MUS=$2; FPS=${3:-24}
D=$(dirname "$0")
python3 "$D/captions.py" "$W/text.txt" "$W/voice" "$W/caps.ass"
ffmpeg -v error -y -framerate "$FPS" -i "$W/frames/%04d.jpg" -i "$W/voice/voice.wav" \
  -vf "scale=1080:1920:flags=lanczos,vignette=angle=PI/6,ass=$W/caps.ass" -c:v libx264 -preset medium -crf 16 -pix_fmt yuv420p \
  -c:a pcm_s16le -shortest "$W/master.mov"
MUSIC_VOL=${MUSIC_VOL:-0.16} bash "$D/../finish.sh" "$W/master.mov" "$W/cover.jpg" "$W/final.mp4" -14 "$MUS"
