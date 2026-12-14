import os

ENTRY = """LOCK LOOK(swap[],never locks)
1 SHEET[Milo,9,round face,amber eyes,freckles,teal bob,mustard hoodie/red scarf,4-head,teal/gold/red]:front/side/back,6 faces/4 poses,hands/props.
2 LOCK verbatim:'same Milo,same face/hair/outfit/palette/proportions,flat2D,cel shade.'+front/pose refs(ref.8-1;LoRA fixed wt);same model/seed.
3 SHOT=LOCK+[action/expression]+[set/props fixed]+[shot+move]+[light],3-5s;start=prev end,cut on motion.
4 NEGATIVE:new person,age/hair/outfit change,bad fingers/hands/face,morph/flicker,text/logo/watermark,photo/3D.
5 VOICE 1ID[warm child,145wpm],same TTS,batch,-16LUFS,denoise;<=12wds/shot,.3s pause;lip-sync final audio;close-up iff sync passes.
6 SOUND ambience-28dB,music-22dB ducked,1SFX set,hit/action;phone check.
7 QC regen fails;deflicker,2x upscale,interp24/30fps,1LUT;H.264 1080x1920 CRF18,AAC48k.
8 FIX drift:raise ref/shorten;swap:restate LOCK;hands:med/hide;voice:same-ID rerender;flicker:seed/lower motion.Check 1st/mid/last face/outfit/voice/audio/artifacts."""

def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    assert ENTRY.strip()
    for k in ("SHEET", "LOCK", "SHOT", "NEGATIVE", "VOICE", "SOUND", "QC", "FIX"):
        assert k in ENTRY, k
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(len(ENTRY))

if __name__ == "__main__":
    main()
