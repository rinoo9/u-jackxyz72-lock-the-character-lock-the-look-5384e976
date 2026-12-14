import os

ENTRY = """LOCK FORMULA
1) Sheet: front/side/back/face close-up, one outfit. Freeze anchors verbatim: [face/eyes/brows/nose], [hair color/style/length], [outfit+shoes], [palette hex], [proportions], [prop].
2) Shot template: [anchors]+[action]+[camera size/angle/lens/move]+[lighting]+[style]+[background]. Negative: new face/outfit, extra fingers, morphing, flicker, text, watermark.
3) Continuity: same seed + reference image/character ID or LoRA/adapter 0.6-0.8; keep wardrobe/prop/set; start each shot from prior last frame; cut on action; 3-5s shots.
4) Voice lock: one profile [age/gender/accent/pitch/pace], same TTS/clone settings; dialogue max 2.5 words/sec, 0.3s pauses; lip-sync on final cut; ambience -24dB, music -18dB ducked, SFX on action frame.
5) Polish: denoise, deflicker, repair hands/face drift, upscale 2x, interpolate 24/30fps, H.264 CRF 16-18, AAC 320k.
QC: same face/outfit/voice, no flicker/morph? Drift: raise reference strength, simplify motion, regen from anchor frame."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
