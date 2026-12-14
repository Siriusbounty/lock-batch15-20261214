#!/usr/bin/env python3
"""Write the reusable AI-video character-lock formula to entry.txt."""
import os

FORMULA = """LOCK-LOOK (reuse/scene)
1 REF sheet:front/3-4/profile/expr/poses/outfit;anchors:face,eyes,hair+color,skin,head:body,palette hex,outfit,props.ASYMMETRY FINGERPRINT:1 one-sided marker(teal star clip,LEFT hair);never mirror.
2 SHOT:"[Name],[anchors],[clip LEFT],[action/emotion],[wardrobe/prop],[place],[cam lens/angle/move],[light],[style];neg:morph,extra limbs,outfit swap,mirrored clip,text"
3 CONTINUITY:same refs+seed+LoRA/adapter if avail.;lock wardrobe/palette/set;storyboard keys;match eyeline,screen/light dir;last frame>next first.
4 VOICE:fixed age/timbre/accent/pace/pitch;1 TTS/actor take/line,timed to board;lip-sync post picture-lock;ambience,music ducked,SFX on beats.
5 QC:upscale,interpolate,deflicker,fix hands/face;export master+captions.
REJECT-GATE/shot,binary:clip correct side AND face/outfit/palette=ref?NO:reject+regen(seed/strength only),never edit forward.YES:lock.
FIX drift:raise ref/LoRA,lower motion;flip:unmirror+LEFT;lip:re-time/shorten;flicker:interpolate/less detail."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(FORMULA) <= 1000, len(FORMULA)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
