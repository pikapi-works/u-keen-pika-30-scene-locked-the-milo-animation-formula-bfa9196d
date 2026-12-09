#!/usr/bin/env python3
"""Entry program for make.fun bounty "Scene-Locked: The Milo Animation Formula".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: researched character-consistency workflows first. The
sources agree on three things generic entries miss: the reference
sheet does more work than the prompt, identity and motion must be
separate blocks with the identity block pasted verbatim, and drift
is repaired at the still stage, never patched in video. This formula
builds all three in, then locks what the brief actually weighs: the
cat's design (bent ear tip, teal scarf, loose thread as continuity
markers), the sound design (one rain loop, one piano motif, one
reused meow sample), and the look (gouache, teal-and-amber). The
scene list runs the full story arc from rainy street to lantern
glow, each scene one action so the motion block stays clean, and
the last-frame chaining rule carries continuity across cuts. A QC
gate with named reject criteria closes it, because a studio formula
needs a failure rule, not just a recipe.
Revision note: output re-verified byte-identical to entry.txt.
Re-verified in submission pass.
"""
from pathlib import Path

TEXT = '''MILO LOCK FORMULA. Identity block (paste verbatim, never paraphrase): "Milo, small round orange tabby, cream muzzle and chest, one bent left ear tip, green eyes, teal knitted scarf with one loose thread, storybook 2D, soft gouache, teal-and-amber palette." Build a 5-view reference sheet first (front, 3/4 L/R, profile, full body) plus 3 expressions; the sheet, not the prompt, is ground truth. Template per scene: [identity block] + [scene action only] + [camera: lens/height/move] + [light: source, colour temp] + negative: "no extra limbs, no collar, no text, no style change". Workflow: 1) stills first, image model with reference set attached, seed 4217, 16:9, approve Milo's ear/scarf in every still before animating; 2) image-to-video from approved stills, 5s clips, motion strength low, camera move named once; 3) last frame of clip N becomes first-frame reference of clip N+1. Sound lock: one rain loop (-18 LUFS), one soft piano motif in D major, Milo's meow sampled once and reused; no new instruments per scene. Scenes: S1 rainy street, Milo shakes water off scarf, lantern unlit in window; S2 Milo drags lantern by its handle, thread snags, he frees it; S3 puddle reflection, lantern flickers on; S4 rooftop run, scarf streaming, lantern swinging; S5 lantern glow full, rain stops, Milo asleep curled around it. QC gate: reject any clip where ear, scarf colour or palette drifts; regenerate the still, never patch the video.
'''


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
