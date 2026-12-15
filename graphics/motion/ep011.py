"""Episode 011 (Elizabeth Holmes, explained) visuals, cut to the sound timeline from sound/ep011/ep011_mix.py.
Thomas (slate V-neck over a light blue oxford) in 9 LongCat clips laid over his lines once their frames exist
(presenter/clips/frames/thomas_e11_*_720p, made by scripts/ep011_clip_frames.sh); until then a sentence holds his
place, never a still of him (rule 18b).

Usage:
  python3 ep011.py <timeline.json> <audio|none> <out.mp4> [--still T out.png ...] [--from S --to E] [--list]
Guards (stop the render): no design or picture used twice (check_unique), no scene under 1 s (check_no_flash),
no scene over 5 s (check_max_scene). Every line is cut into <=5 s shots, each shot a different picture.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine  # noqa: E402
import scenes as S  # noqa: E402
import scenes_ep005 as E  # noqa: E402
import scenes_ep006 as X  # noqa: E402
import scenes_ep009 as N  # noqa: E402
import scenes_ep011 as K  # noqa: E402

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
_IMG = os.path.join(ROOT, "illustrations", "ep011", "img")
S.ILL_DIR = _IMG
S.END_NOTE = "Sources in the description"
MAX_SHOT = 5.0
THOMAS_REF = os.path.join(ROOT, "presenter", "reference", "thomas_ref_ep011_1920x1080.png")
CLIPS = os.path.join(ROOT, "presenter", "clips", "frames")
CLIP_PLAN = os.path.join(ROOT, "presenter", "clips", "inputs", "ep011_clip_plan.json")
CLOSE = (1.3, 960.0, 440.0)
FIT720 = dict(scale=1920 / 1312, ox=0.0, oy=25.0)

OUTSIDE = {"a1_campus_arches", "t3_tower_glass", "d6_courthouse", "f2_prison_camp", "f6_texas_road", "c10_mirage",
           "b13_military_tent", "d2b_bench_phone"}
FOG = {"f6_texas_road": dict(floor=0.5, speed=25, haze=0.15, density=0.3),
       "c10_mirage": dict(floor=0.55, speed=28, haze=0.12, density=0.3)}
LIGHTS = {}          # filled from illustrations/ep011/lights.json once the images exist (every light flickers)
_LJ = os.path.join(ROOT, "illustrations", "ep011", "lights.json")
if os.path.exists(_LJ):
    LIGHTS = {k: tuple(v) for k, v in json.load(open(_LJ)).items()}
REJECTED = set()
if os.path.exists(os.path.join(ROOT, "illustrations", "ep011", "rejected.json")):
    REJECTED = set(json.load(open(os.path.join(ROOT, "illustrations", "ep011", "rejected.json"))))


def _have(name):
    if name in REJECTED:
        return False
    return all(os.path.exists(os.path.join(_IMG, f)) for f in (f"{name}.jpg", f"{name}_depth.png"))


def il_params(name, move="in", **p):
    q = dict(name=name, move=move, warm=False)
    if name in OUTSIDE:
        q["motes"] = False
    if name in LIGHTS:
        x, y, r, mode = LIGHTS[name]
        q["flick"] = dict(lights=[dict(x=x, y=y, r=r, thr=0.55, amb=0.5)], mode=mode,
                          depth=0.3 if mode == "flicker" else 0.45, seed=sum(map(ord, name)) % 97)
    if name in FOG:
        q["fog"] = FOG[name]
    q.update(p)
    return q


def blank(ctx, t, d, **p):
    """Nothing but the theme backdrop."""


def _off(fn, off):
    def g(ctx, t, d, **p):
        return fn(ctx, t + off, d + off, **p)
    g.base = getattr(fn, "base", fn)
    g.__name__ = getattr(fn, "__name__", "scene")
    return g


# ---------------- Thomas (from ep008) ----------------
def thomas(ctx, t, d, **p):
    """Thomas, pushed in 3.5% from the top so the front edge of the desk stays out of frame."""
    ctx.save()
    ctx.translate(E.W / 2, 0)
    ctx.scale(1.035, 1.035)
    ctx.translate(-E.W / 2, 0)
    S.presenter(ctx, t, d, **p)
    ctx.restore()


def thomas_shots(tl):
    if not os.path.exists(CLIP_PLAN):
        return []
    v = {e["id"]: (e["t"], e["t"] + e["dur"]) for e in tl["events"] if e["kind"] == "voice"}
    out = []
    for c in json.load(open(CLIP_PLAN))["clips"]:
        fr = os.path.join(CLIPS, c["name"])
        if not (os.path.isdir(fr) and any(f.endswith(".png") for f in os.listdir(fr))):
            continue
        if c["first"] not in v or c["last"] not in v:
            continue
        t0 = v[c["first"]][0] - c["lead"]
        a = v[c["first"]][0] - min(c["lead"], 0.35)
        b = v[c["last"]][1] + c.get("tail", 0.35)
        out.append((a, b, fr, t0, c.get("camera", "M")))
    out.sort(key=lambda x: x[0])
    for i in range(len(out) - 1):
        if out[i][1] > out[i + 1][0]:
            out[i] = (out[i][0], out[i + 1][0]) + out[i][2:]
    return out


def overlay_thomas(T, shots):
    """Cut the graphics where a clip sits; a remainder under 1 s next to a clip joins the clip or its neighbour."""
    out = []
    for a, b, fn, p in T:
        pieces = [(a, b)]
        for sa, sb, *_ in shots:
            nxt = []
            for pa, pb in pieces:
                if sb <= pa or sa >= pb:
                    nxt.append((pa, pb))
                    continue
                if pa < sa:
                    nxt.append((pa, sa))
                if sb < pb:
                    nxt.append((sb, pb))
            pieces = nxt
        for pa, pb in pieces:
            if pb - pa < 1.0 and (pa, pb) != (a, b):
                out.append((pa, pb, blank, {}))
            elif pa == a:
                out.append((pa, pb, fn, p))
            else:
                out.append((pa, pb, _off(fn, pa - a), p))
    first = min((x[0] for x in shots), default=None)
    for a, b, fr, t0, cam in shots:
        clip = dict(frames=fr, start=t0 - a, **FIT720)
        lt = 0.6 if a == first else 99
        out.append((a, b, thomas, dict(image_path=THOMAS_REF, lower_third_at=lt, clip=clip,
                                       zoom=CLOSE if cam == "C" else None)))
    out.sort(key=lambda x: x[0])
    # a blank sliver next to a clip: give it to the scene before it (no flash to an empty backdrop)
    res = []
    for x in out:
        if res and x[2] is blank and x[1] - x[0] < 1.0 and res[-1][2] is not thomas:
            pa, pb, f, q = res[-1]
            res[-1] = (pa, x[1], f, q)
            continue
        res.append(x)
    return res


# ---------------- the cut ----------------
def build(tl):
    ev = tl["events"]
    voice = [e for e in ev if e["kind"] == "voice"]
    v = {e["id"]: (e["t"], e["t"] + e["dur"]) for e in voice}
    order = [e["id"] for e in voice]
    cards = [e["t"] for e in ev if e["kind"] == "card"]
    total = tl["total"]
    T = []

    s = lambda k: v[k][0]
    e = lambda k: v[k][1]

    def span_end(k):
        i = order.index(k)
        nxt = v[order[i + 1]][0] if i + 1 < len(order) else total
        c = [x for x in cards if s(k) < x < nxt]
        return c[0] if c else nxt

    def P(fn, **p):
        return (fn, p)

    def IL(name, move="in", fallback=None, **p):
        if _have(name):
            return (S.illus, il_params(name, move, **p))
        return (S.statement, dict(line=fallback or p.get("statement") or p.get("line") or p.get("kicker") or " ",
                                  color=S.GREY))

    def ST(line, color=None, v=0):
        return (E.statement_v, dict(v=v, line=line, color=color or S.INK))

    def L(k, *shots, cuts=None, end=None):
        """Line k (from its start to the next line / card) cut into the given shots, evenly or at `cuts`
        (fractions of the span)."""
        a, b = s(k), (end if end is not None else span_end(k))
        n = len(shots)
        fr = cuts or [i / n for i in range(1, n)]
        edges = [a] + [a + f * (b - a) for f in fr] + [b]
        for (fn, p), x0, x1 in zip(shots, edges, edges[1:]):
            T.append((x0, x1, fn, p))

    def TH(k, fallback, end=None):  # under a Thomas line (covered by his clip once it exists)
        L(k, ST(fallback, S.GREY, v=1), end=end)

    def CH(a, b, fn, **p):
        T.append((a, b, fn, p))

    # ---------------- TEASER ----------------
    T.append((0.0, s("t1"), K.drop_hero, dict(kicker="ONE DROP")))
    L("t1", IL("t1_fingertip_drop", "in", statement="One drop of blood."))
    L("t2", IL("t2_drop_falling", "in", kicker="THE PROMISE", statement="Hundreds of tests. One drop."))
    L("t3", P(N.count_up, value=9, prefix="$", suffix=" BILLION", caption="VALUED AT · 2014 · ABOUT", count_for=0.9,
              source="[S22]"))
    L("t4", IL("t4_cinema_screen", "in", kicker="A NEW DOCUMENTARY", statement="“I never lied.”"))
    L("t5", IL("t5b_jury_chairs", "in", statement="A jury heard something else."))
    L("t6", P(K.tests_grid, big="12 OF ~300", lit_at=1.2, source="[S11]"),
        IL("t6_twelve_vials", "in", kicker="PER THE TRIAL EVIDENCE", statement="Just twelve."))
    L("t7", ST("This is what the documentary doesn't show you.", S.AMBER, v=2))
    CH(cards[0], s("i1"), S.title_card, title="THE DROP")

    # ---------------- THOMAS + STATUS + MAP ----------------
    TH("i1", "The court record, not the movie.")
    TH("i2", "Convicted. Her appeal failed.")
    L("i3", P(E.status_board, title="AS OF 13 DECEMBER 2026", rows=[("THE VERDICT", "Final"),
                                                                   ("THE SENTENCE", "Being served")]))
    m0 = s("m1")
    L("m1", P(N.episode_map, rows=[("THE MACHINE", "WHAT IT COULD DO"), ("THE DEMOS", "WHAT VISITORS SAW"),
                                    ("THE MONEY", "WHAT INVESTORS WERE TOLD")],
              ticks=[1.0, 2.2, 3.4]),
        ST("And what she says now.", S.AMBER), cuts=[0.62])
    CH(cards[1], s("a1"), E.chapter_v, v=0, title="The promise", kicker="CHAPTER 1 · 2003")

    # ---------------- ACT 1: THE PROMISE ----------------
    L("a1", IL("a1_campus_arches", "in", kicker="2003 · STANFORD", line="Nineteen years old."),
        P(S.location_card, when="2003", where="A company is born", source="[S1]"))
    L("a2", IL("a2b_dorm_desk_leaving", "in", kicker="SOON AFTER", statement="She drops out. Theranos."))
    L("a3", P(S.checklist, title="THE IDEA", items=[(0.3, "No needle in the arm"), (1.5, "No vials")]),
        IL("a3_needle_vials", "left", statement="Simple. And huge."))
    L("a4", IL("a4b_tiny_cartridge", "in", kicker="A FEW DROPS · A SMALL MACHINE"),
        P(S.kinetic, line="Fast. Cheap. From a finger.", highlight=("finger.",)))
    L("a4b", ST("Why did it sound like magic?", v=3))
    L("a4c", IL("a4c_vein_tubes", "in", kicker="A NORMAL BLOOD TEST", statement="A few tubes. Millilitres."))
    L("a4d", P(K.tube_compare), IL("a4d_capillary", "in", statement="Fewer molecules. A weaker signal."))
    L("a4e", ST("Hundreds of tests on that? If it worked.", S.AMBER, v=4))
    L("a5", IL("a5_money_stacks", "up", kicker="INVESTORS", statement="About $945 million.", source="[S3]"))
    L("a6", IL("a6_board_chairs", "in", kicker="HER BOARD", statement="Former cabinet secretaries."),
        IL("b16_pharmacy_shelves", "right", kicker="WALGREENS", statement="Her tests, in its stores."))
    L("a6b", IL("a6b_locked_corridor", "in", statement="Almost everything secret."),
        ST("Even many of her own staff saw only part of it.", S.GREY, v=5))
    L("a7", IL("a7_magazine_stack", "in", kicker="2014", statement="On magazine covers."),
        P(E.big_number_v, v=0, value=9, prefix="$", suffix="B", caption="THE YOUNGEST SELF-MADE WOMAN BILLIONAIRE",
          count_for=0.8, source="[S22]"))
    L("a8", ST("There was just one problem.", S.RED, v=0))
    TH("a9", "The machine couldn't do what she said.")
    CH(cards[2], s("b1"), E.chapter_v, v=1, title="The machine", kicker="CHAPTER 2 · THE EDISON")

    # ---------------- ACT 2: THE MACHINE ----------------
    L("b1", P(K.edison_box, sub="THERANOS · ITS OWN ANALYSER"))
    L("b2", IL("b1_edison_open", "in", kicker="ABOUT 300 TESTS", statement="For tiny samples."))
    L("b3", P(K.tests_grid, v=1, lit_at=0.8, source="[S11]"))
    L("b4", IL("b4_big_analyzer", "in", kicker="THE REST", statement="Other companies' machines."),
        ST("Some of them quietly modified.", S.GREY, v=1))
    L("b5", IL("b6_demo_room", "in", kicker="THE DEMOS", statement="Important visitors."))
    L("b6", P(K.edison_box, mode="null", source="[S11]"))
    L("b7", ST("It looked busy. It tested nothing.", S.AMBER, v=2))
    L("b8", P(K.sample_detour, source="[S11]"), IL("b8_sample_carried", "in", statement="Run in secret."))
    TH("b9", "Then there were the reports.")
    L("b10", IL("b10_report_stamp", "in", kicker="SHOWN TO INVESTORS", statement="Studies. Big drug companies."),
        ST("Pfizer. GlaxoSmithKline. Schering-Plough.", S.INK, v=1))
    L("b11", P(E.explainer_v, v=0, name="THE COMPANIES SAID", lines=[(0.3, "Never validated the technology"),
                                                                   (2.2, "Never agreed to the logos")],
               source="[S11]"),
        ST("Their names, without their consent.", S.GREY, v=3))
    L("b12", P(K.report_logos, names=("PFIZER", "GSK", "SCHERING-PLOUGH"), stamp_at=0.6, source="[S11]"))
    L("b13", IL("b13_military_tent", "in", kicker="TOLD TO INVESTORS", statement="Used by the military."))
    L("b14", P(E.quote_v, v=0, quote="Never used on a single service member.", who="JAMES MATTIS · TESTIMONY",
               source="[S11]"),
        ST("Not one.", S.RED, v=4))
    L("b15", P(E.clock_card, time_s="DEC 2013", label="A CALL WITH INVESTORS", sub="SPECIAL OPERATIONS FORCES",
               source="[S11]"),
        ST("Work with special operations forces.", S.GREY, v=0))
    L("b16", P(N.fact_split, left=("WALGREENS · INVESTORS HEARD", "Expanding", "TOLD"),
               right=("WALGREENS · PER THE COURT", "Shrinking", "REAL"), at=1.4, source="[S11]"))
    L("b17", ST("According to the court, it was actually shrinking.", S.AMBER, v=5))
    CH(cards[3], s("c1"), E.chapter_v, v=2, title="The money", kicker="CHAPTER 3 · 2012–2015")

    # ---------------- ACT 3: THE MONEY ----------------
    TH("c1", "Now follow the money.")
    L("c2", P(N.count_up, v=1, value=0, prefix="$", suffix="", caption="REVENUE · 2012 AND 2013", count_for=0.4,
              source="[S11]"))
    L("c3", P(X.record_board, title="NET LOSSES", source="[S11]",
              rows=[(0.4, "2012", "−$57M", S.RED), (1.6, "2013", "−$92M", S.RED)]))
    L("c4", IL("c2_empty_cashbox", "in", kicker="LATE 2013", statement="$15 million left."),
        P(K.cash_runway, source="[S11]"))
    L("c5", IL("c4_hourglass_money", "in", statement="Then the big new money came in."))
    L("c6", P(N.count_up, v=4, value=230, prefix="$", suffix="M", caption="PROJECTED PROFIT · 2015 · SHOWN TO ONE INVESTOR",
              count_for=1.0, source="[S11]"),
        ST("A projection. For 2015.", S.GREY, v=0))
    L("c7", P(N.count_up, v=3, value=200, prefix="$", suffix="M", caption="DEFENCE DEPARTMENT REVENUE · AS TOLD",
              count_for=1.0, source="[S11]"))
    L("c8", P(S.question, q="What did it report to the tax office?", small="2015"))
    L("c9", P(E.big_number_v, v=1, value=1.9, prefix="$", suffix="M", decimals=1, caption="INCOME · 2015 · ABOUT",
              count_for=0.8, source="[S11]"))
    L("c10", IL("c10_mirage", "in", kicker="THE APPEALS COURT", statement="“Nothing more than a mirage.”",
                source="[S11]"))
    L("c11", P(K.money_gap, source="[S11]"), ST("Side by side.", S.GREY, v=1))
    L("c12", ST("That gap is what the case was about.", S.INK, v=4),
        ST("Not a bad bet. What investors were told.", S.AMBER, v=2))
    L("c13", P(S.code_names, title="SO FAR", rows=[("12", "TESTS ON THE MACHINE"), ("0", "TESTED AT THE DEMOS"),
                                                     ("$2M", "BURNED A WEEK")]),
        ST("Every fraud case turns on one thing.", S.GREY, v=3))
    L("c14", ST("Who knew?", S.AMBER, v=0), ST("And what were they told?", v=4))
    CH(cards[4], s("d1"), E.chapter_v, v=3, title="The verdict", kicker="CHAPTER 4 · 2015–2025")

    # ---------------- ACT 4: THE VERDICT ----------------
    L("d1", IL("d1_newsroom_night", "in", kicker="2015 · THE WALL STREET JOURNAL", statement="A reporter asks."))
    L("d2", IL("d2b_bench_phone", "in", kicker="A SOURCE", statement="Tyler Shultz. Young. Inside.",
               source="[S23]"))
    L("d2b", P(K.whistle_line, source="[S23]"))
    L("d2c", P(S.dossier, stamp="HIS\nTESTIMONY", lines=[(0.3, "Told his grandfather"), (1.4, "the tests didn't work")],
               source="[S23]"),
        ST("His grandfather stood by Holmes.", S.GREY, v=5))
    L("d3", IL("d3_empty_lab", "in", statement="Within three years, gone.", source="[S24]"))
    L("d4", P(S.countdown, label="MARCH 2018", sub="THE SEC · “A MASSIVE FRAUD”", kicker="CHARGED"),
        ST("Charged by the regulator.", S.GREY, v=0))
    L("d4b", P(N.count_up, v=2, value=700, prefix="$", suffix="M+", caption="RAISED ON EXAGGERATED CLAIMS · PER THE SEC",
               count_for=0.9, source="[S2]"))
    L("d4c", P(E.explainer_v, v=1, name="SHE SETTLES · NO ADMISSION", lines=[(0.3, "$500,000 penalty"),
                                                                          (1.4, "Gives up control")], source="[S2]"),
        P(N.paper_note, v=0, title="SEC · CIVIL CASE · SETTLED", items=[(0.3, "Neither admits nor denies")],
          source="[S2]"))
    L("d5", P(N.stamp_timeline, title="FEDERAL COURT · SAN JOSE", every=1.2,
              items=[("JUNE 2018", "INDICTED", True), ("WITH", "SUNNY BALWANI", False)], source="[S1]"),
        IL("d6_courthouse", "up", kicker="THREE MONTHS LATER", statement="A criminal case."))
    L("d6", P(K.verdict_board, source="[S1]"), ST("Guilty on four counts.", S.RED, v=1))
    L("d7", ST("On the charges about patients: acquitted.", S.AMBER, v=2))
    L("d8", IL("d8_gavel", "in", kicker="NOVEMBER 2022", statement="Eleven years and three months."),
        ST("And $452 million to pay back.", S.AMBER, v=3))
    L("d8b", P(E.chain_bars, title="RESTITUTION · $452M", rows=[("12 INVESTORS", 397, "ABOUT"),
                                                                ("WALGREENS + SAFEWAY", 54.5, "ABOUT")],
               total_line="$452M", source="[S11]"),
        ST("Shared with Balwani.", S.GREY, v=3))
    L("d9", P(E.countdown_v, v=0, label="155 MONTHS", sub="BALWANI · ALMOST 13 YEARS", kicker="HIS SENTENCE"))
    L("d10", P(E.quote_v, v=1, quote="Half-truths and outright lies.", who="NINTH CIRCUIT · 2025", source="[S11]"),
        P(S.timeline, title="THE APPEAL", points=[("2022", "Convicted"), ("2025", "Upheld"), ("2026", "Final")]))
    L("d10b", P(S.explainer, name="The Supreme Court", lines=[(0.3, "Balwani: asks it to hear his case"),
                                                                (1.8, "Holmes: not part of it")], source="[S13]"),
        ST("Holmes is not part of that petition.", S.GREY, v=4))
    CH(cards[5], s("e1"), E.chapter_v, v=4, title="What she says now", kicker="CHAPTER 5 · THE FILM")

    # ---------------- ACT 5: WHAT SHE SAYS NOW ----------------
    TH("e1", "Why is everyone talking about her again?")
    L("e2", IL("t3_tower_glass", "in", kicker="THIS AUTUMN", statement="A documentary. You Can See Everything.",
               source="[S17]"))
    L("e3", IL("e3_home_cameras", "in", kicker="FILMED AT HER HOME", statement="Before prison.", source="[S17]"))
    L("e3b",
        P(X.death_counter, n=34, count_for=1.4, caption="days of cameras inside the house",
          sub="FILMED AT HOME · BEFORE PRISON", source="[S17]"),
        ST("Her husband. Their two young children.", S.GREY, v=5))
    L("e3c", ST("September: Telluride.", S.INK, v=1), ST("October: cinemas.", S.GREY, v=0))
    L("e4", P(E.quote_v, v=2, quote="She says she never lied.", who="IN THE FILM", source="[S17][S18]"))
    L("e5", ST("A mother. A family.", S.INK, v=5),
        ST("A woman who still believes in the idea.", S.GREY, v=1))
    L("e6", P(K.film_vs_record, source="[S11]"),
        P(E.explainer_v, v=2, name="NOT IN FRONT OF YOU", lines=[(0.2, "The twelve tests"), (0.9, "The null protocol"),
                                                                (1.6, "The logos")]))
    L("e7", P(E.quote_v, v=3, quote="Still lying.", who="TYLER SHULTZ · HIS VIEW · STAT", source="[S20]"))
    L("e7b", P(E.explainer_v, v=3, name="SEVERAL CRITICS", lines=[(0.3, "A portrait"), (1.4, "Not a retrial")],
               source="[S21]"),
        ST("A portrait. Not a retrial.", S.AMBER, v=2))
    TH("e8", "The verdict isn't a view.")
    L("e9", ST("One more scene.", S.GREY, v=3), IL("e9_new_lab_bench", "in", kicker="BILLY EVANS · HER HUSBAND",
                                                  statement="A blood testing start-up."))
    L("e10", P(E.quote_v, v=4, quote="Theranos 2.0.", who="BILLY EVANS · IN THE FILM", source="[S17][S19]"))
    L("e11", P(E.explainer_v, v=4, name="HIS COMPANY SAYS", lines=[(0.3, "Holmes has nothing to do with it")],
               source="[S19]"))
    CH(cards[6], s("f1"), N.chapter_label, v=0, title="Where it stands", kicker="AS OF 13 DECEMBER 2026")

    # ---------------- ACT 6: WHERE IT STANDS ----------------
    TH("f1", "Here is where it stands.")
    L("f2", P(K.sentence_bar, cut_at=0.8, source="[S8]"), ST("A rule for first-time offenders.", S.GREY, v=4))
    L("f3", P(E.quote_v, v=5, quote="Does not diminish the enormity of her crimes.", who="THE JUDGE · MARCH 2026",
              source="[S8]"))
    L("f4", P(E.explainer_v, v=5, name="PROSECUTORS OBJECTED", lines=[(0.3, "She never accepted"),
                                                                     (1.2, "responsibility for the fraud")],
              source="[S8]"),
        ST("They objected.", S.GREY, v=5))
    L("f5", IL("f2_prison_camp", "in", kicker="PROJECTED RELEASE", statement="February 2030.", source="[S14]"))
    L("f6", IL("f6_texas_road", "right", kicker="AUGUST 2027", statement="A halfway house in Austin, Texas.",
               source="[S14]"),
        P(E.countdown_v, v=1, label="AUG 2027", sub="AUSTIN · TEXAS", kicker="HALFWAY HOUSE"))
    L("f7", P(N.paper_note, v=1, title="A REQUEST TO THE PRESIDENT", items=[(0.3, "Commute the sentence")],
              stamp="PENDING", stamp_at=1.4, source="[S15]"))
    L("f8", ST("As of this video: still pending.", S.AMBER, v=1))
    L("f9", P(E.post_card, v=1, when="2026", who="HER POST", lines=[(0.3, "This is not over.")], source="[S16]"))
    L("f10", P(S.big_number, value=452, prefix="$", suffix="M", caption="RESTITUTION ORDERED", count_for=0.8,
               source="[S11]"),
        ST("Ordered by a judge.", S.GREY, v=0))
    L("f11", ST("Paid back so far: very little of it.", S.RED, v=2))
    CH(cards[7], s("k1"), N.chapter_label, v=1, title="The record", kicker="SIPHON FILES")

    # ---------------- CLOSE ----------------
    L("k1", IL("k1_drop_on_glass", "in", statement="A small thing. A lot of trust."))
    L("k2", P(S.silhouettes, caption="Patients trusted the result. Investors trusted the numbers."),
        ST("A jury looked at both.", S.AMBER, v=1))
    L("k3", P(K.two_doors))
    L("k4", ST("Not medical or financial advice.", S.GREY, v=2), ST("Sources in the description.", S.GREY, v=3))
    k_end = min(total, e("k5") + 1.4)
    TH("k5", "This is Siphon Files.", end=k_end)
    T.append((k_end, total, S.end_card, {}))

    T.sort(key=lambda x: x[0])
    T[:] = _fill_gaps(T, total)
    out = overlay_thomas(T, thomas_shots(tl))
    check_unique(out)
    check_no_flash(out, total)
    check_max_scene(out, total)
    return out, total


def _fill_gaps(T, total):
    out = []
    for i, (a, b, fn, p) in enumerate(T):
        if i + 1 < len(T):
            na = T[i + 1][0]
            if b < na - 0.02 and na - b < 1.5:
                b = na
            elif b > na:
                b = na
        out.append((a, b, fn, p))
    return [x for x in out if x[1] - x[0] > 0.02]


def check_unique(T):
    seen, T0 = set(), []
    for a, b, fn, p in T:
        if id(p) not in seen:
            seen.add(id(p))
            T0.append((a, b, getattr(fn, "base", fn), p))
    free = (S.statement, S.black, E.statement_v, blank, S.illus, X.clip3d, thomas)
    designs = [(fn.__name__, p.get("v"), p.get("mode")) for a, b, fn, p in T0 if fn not in free]
    dd = sorted({d for d in designs if designs.count(d) > 1}, key=str)
    names = [p["name"] for a, b, fn, p in T0 if fn in (S.illus, X.clip3d)]
    dn = sorted({n for n in names if names.count(n) > 1})
    if dd or dn:
        raise SystemExit(f"REPEAT: designs {dd} pictures {dn}")


def check_no_flash(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a < 1.0 and fn is not S.black and fn is not blank and fn is not thomas]
    if bad:
        raise SystemExit(f"FLASH: scenes shorter than 1 s at {bad} - fix the cut before rendering")
    T2 = sorted(T, key=lambda x: x[0])
    for (a1, b1, f1, _), (a2, b2, f2, _) in zip(T2, T2[1:]):
        if a2 < b1 - 0.05:
            raise SystemExit(f"OVERLAP: {getattr(f1, '__name__', '?')} {a1:.2f}-{b1:.2f} and "
                             f"{getattr(f2, '__name__', '?')} {a2:.2f}")
        if a2 - b1 > 0.05:
            raise SystemExit(f"GAP: {b1:.2f}-{a2:.2f} after {getattr(f1, '__name__', '?')}")


def check_max_scene(T, total):
    bad = [(round(a, 2), round(b, 2), getattr(fn, "__name__", "?")) for a, b, fn, p in T
           if b - a > MAX_SHOT + 1e-3 and fn is not S.end_card]
    if bad:
        raise SystemExit(f"TOO LONG (> {MAX_SHOT} s): {bad}")
    if T[0][0] > 0.05 or T[-1][1] < total - 0.05:
        raise SystemExit("timeline does not cover the whole episode")


def main():
    args = sys.argv[1:]
    tl = json.load(open(args[0]))
    T, total = build(tl)
    if "--list" in args:
        for a, b, fn, p in T:
            print(f"{a:7.2f} {b:7.2f} {b - a:4.1f}  {getattr(fn, '__name__', '?'):16s} "
                  f"{p.get('name') or p.get('line') or p.get('title') or ''}")
        print(len(T), "shots ·", f"{total:.1f}s")
        return
    if "--still" in args:
        i = args.index("--still")
        for k in range(i + 1, len(args), 2):
            if args[k].startswith("--"):
                break
            engine.still(T, float(args[k]), args[k + 1])
            print("still", args[k], args[k + 1])
        return
    frames = None
    if "--from" in args:
        a = float(args[args.index("--from") + 1])
        b = float(args[args.index("--to") + 1])
        frames = range(int(a * engine.FPS), int(min(b, total) * engine.FPS))
    audio = None if args[1] == "none" else args[1]
    engine.render(T, total, args[2], audio=audio, frames=frames)
    print("wrote", args[2])


if __name__ == "__main__":
    main()
