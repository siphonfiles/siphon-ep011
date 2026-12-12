"""Ep. 011 (Elizabeth Holmes, explained) sound plan, same engine as ep. 001-009.
Thomas lines (i1, i2, a9, b9, c1, e1, e8, f1, k5) are always dry: every music stop is a fade that ends before them.
Usage: python3 sound/ep011/ep011_mix.py <voice_dir> <out.wav>   (writes <out>.timeline.json too)"""
import json, os, sys
import numpy as np
from scipy.io import wavfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import episode_mix as EM  # noqa: E402
from sting_design import SR  # noqa: E402

V = lambda i, p=0.5: [("voice", i), ("pause", p)]
H = lambda i, p=0.8: [("voice", i), ("hit",), ("pause", p)]
SECTION = 1.2
FADE = ("music", "fade:4.0", -2.8)

P = []
# TEASER
P += [("level", "teaser"), ("music", "full"), ("pause", 1.2)]
P += V("t1", .7) + V("t2", .6) + H("t3", .8) + V("t4", .6) + H("t5", .9) + V("t6", .7)
P += [("voice", "t7"), ("pause", .25), ("hit",), ("music", "fade")]
P += [("pause", 1.4), ("drop",), ("card", 4.2)]                                   # title
# THOMAS (intro, dry) + STATUS + MAP
P += V("i1", .5) + [("voice", "i2"), ("hit",), ("pause", .8)] + V("i3", .7) + V("m1", SECTION)
# ACT 1: THE PROMISE
P += [("card", 2.4), ("track", "memory_piano"), ("level", "narration"), ("music", "pulse@3")] \
    + V("a1", .6) + V("a2", .7) + V("a3", .6) + V("a4", .8) + V("a4b", .5) + V("a4c", .6) + V("a4d", .7) \
    + V("a4e", .8) + V("a5", .7) + V("a6", .6) + V("a6b", .7) + [("voice", "a7")] + [FADE] + [("pause", .9)] \
    + H("a8", .6) + V("a9", SECTION)
# ACT 2: THE MACHINE
P += [("hit",), ("card", 2.4), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("b1", .6) + V("b2", .6) + H("b3", .7) + V("b4", .8) + V("b5", .7) + V("b6", .5) + H("b7", .7) \
    + [("voice", "b8")] + [FADE] + [("pause", 1.0)] + V("b9", .7) \
    + [("music", "drums@3")] + V("b10", .7) + V("b11", .7) + H("b12", .8) + V("b13", .6) + V("b14", .8) \
    + V("b15", .7) + V("b16", .5) + [("voice", "b17")] + [FADE] + [("pause", SECTION)]
# ACT 3: THE MONEY
P += [("card", 2.2)] + V("c1", .7) \
    + [("track", "vault_run"), ("level", "narration"), ("music", "drums@3")] \
    + V("c2", .6) + V("c3", .7) + V("c4", .7) + H("c5", .7) + V("c6", .7) + V("c7", .8) + V("c8", .9) \
    + H("c9", 1.0) + V("c10", .8) + V("c11", .8) + V("c12", .8) + V("c13", .7) + [("voice", "c14")] + [FADE] \
    + [("pause", SECTION)]
# ACT 4: THE VERDICT
P += [("hit",), ("card", 2.4), ("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("d1", .6) + V("d2", .5) + V("d2b", .6) + V("d2c", .8) + H("d3", .8) + V("d4", .5) + V("d4b", .5) \
    + V("d4c", .8) + V("d5", .8) + H("d6", .6) + V("d7", .8) + V("d8", .6) + V("d8b", .7) + V("d9", .7) \
    + V("d10", .7) + [("voice", "d10b")] + [FADE] + [("pause", SECTION)]
# ACT 5: WHAT SHE SAYS NOW
P += [("card", 2.2)] + V("e1", .8) \
    + [("track", "memory_piano"), ("level", "narration"), ("music", "pulse@3")] \
    + V("e2", .6) + V("e3", .5) + V("e3b", .6) + V("e3c", .8) + H("e4", .8) + V("e5", .7) + V("e6", .8) \
    + [("voice", "e7")] + [FADE] + [("pause", .6)] + V("e7b", .9) + V("e8", .9) \
    + [("music", "clock@3")] + V("e9", .6) + H("e10", .7) + [("voice", "e11")] + [FADE] + [("pause", SECTION)]
# ACT 6: WHERE IT STANDS
P += [("card", 2.2)] + V("f1", .7) \
    + [("track", "heist"), ("level", "narration"), ("music", "pulse@3")] \
    + V("f2", .6) + V("f3", .7) + V("f4", .8) + H("f5", .6) + V("f6", .7) + V("f7", .5) + V("f8", .7) \
    + H("f9", .8) + V("f10", .6) + [("voice", "f11")] + [FADE] + [("pause", SECTION)]
# CLOSE
P += [("card", 2.2), ("track", "memory_piano"), ("level", "key"), ("music", "full@3")] \
    + V("k1", .9) + V("k2", 1.0) + V("k3", .9) + [("voice", "k4")] + [FADE] + [("pause", 1.0)] \
    + V("k5", 1.2) + [("pause", EM.END_FADE + 0.5)]
PLAN = P

if __name__ == "__main__":
    mix, total = EM.render(sys.argv[1], PLAN)
    wavfile.write(sys.argv[2], SR, (np.stack([mix, mix], 1) * 32767).astype(np.int16))
    json.dump(EM.LAST_TIMELINE, open(os.path.splitext(sys.argv[2])[0] + ".timeline.json", "w"), indent=1)
    print("wrote", sys.argv[2], f"{total:.1f}s")
