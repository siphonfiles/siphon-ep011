"""Ep. 011 thumbnail assets (HF credits, requested by the owner 16 Dec 2026, 22:45: "Genereaza pe hf").
Thomas (Qwen-Image-Edit-2511, canonical portrait, ep. 011 outfit) x2 expressions + Z-Image backgrounds x2.
No real people other than Thomas: no Holmes, no actors, no film stills, no logos.
Usage: python scripts/gen_thumb_assets_ep011.py <out_dir>"""
import json, os, shutil, sys, time
from gradio_client import Client, handle_file

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
PORTRAIT = "presenter/portrait_v1_896x1152.png"
TOKEN = os.environ["HF_TOKEN"]
log = []

def first_path(g):
    item = g[0]; img = item.get("image") if isinstance(item, dict) else item
    return img["path"] if isinstance(img, dict) else img

KEEP = ("Keep his face, hair and short stubble exactly as in image 1, same man. He now wears a slate-grey V-neck sweater "
        "over a light blue oxford shirt with the collar visible. Chest-up portrait, head and shoulders large in frame, "
        "body turned slightly to the right of frame, face toward the camera. Plain seamless near-black background. "
        "Photorealistic, 85mm lens, sharp focus on the eyes, natural skin texture.")
THOMAS = {
    "shocked": ("The man from image 1 looking genuinely shocked: eyes wide open, eyebrows raised high, mouth slightly open, "
                "as if he has just read something unbelievable, looking straight into the lens. "
                "Lighting: cool clinical white key light on his face, a thin cyan rim light on hair and shoulder. " + KEEP),
    "doubt": ("The man from image 1 with a hard, doubtful expression: one eyebrow sharply raised, eyes narrowed, lips pressed, "
              "slight head tilt, looking straight into the lens as if saying 'that is not what happened'. "
              "Lighting: one strong cool white light from the left, deep shadow on the right side of his face, "
              "a thin red rim light on the right edge. " + KEEP),
}
BG = {
    "camera_wall": ("A dark film set at night: dozens of small security cameras and studio cameras all pointing at one empty chair "
                    "under a single hard spotlight, their red recording lights glowing, cables on the floor, "
                    "the chair on the left third of the frame, the right half dark and empty, "
                    "cinematic, high contrast, cold teal and black palette with small red accents, photorealistic, "
                    "no people, no faces, no text, no letters, no logos."),
    "blood_vial_screen": ("A single small glass blood vial with dark red blood standing on a black surface, lit by a narrow hard spotlight, "
                          "behind it a huge out-of-focus cinema screen glowing cold white, dust in the light beam, "
                          "the vial on the left third of the frame, the right half dark, cinematic, high contrast, "
                          "photorealistic, no people, no faces, no text, no letters, no logos."),
}

q = Client("Qwen/Qwen-Image-Edit-2511", token=TOKEN)
for i, (name, prompt) in enumerate(THOMAS.items()):
    t = time.time()
    try:
        g, _ = q.predict(images=[{"image": handle_file(PORTRAIT), "caption": None}], prompt=prompt, seed=41 + i,
                         randomize_seed=False, true_guidance_scale=4.0, num_inference_steps=30, height=1152, width=896,
                         rewrite_prompt=False, api_name="/infer")
        dst = os.path.join(OUT, f"thomas_{name}.png"); shutil.copy(first_path(g), dst)
        log.append(dict(kind="thomas", name=name, seconds=round(time.time() - t, 1), file=dst))
    except Exception as e:
        log.append(dict(kind="thomas", name=name, error=f"{type(e).__name__}: {e}"))
    print(log[-1], flush=True)

z = Client("Tongyi-MAI/Z-Image-Turbo", token=TOKEN)
for i, (name, prompt) in enumerate(BG.items()):
    t = time.time()
    try:
        g, used, _ = z.predict(prompt=prompt, resolution="2048x1152 ( 16:9 )", seed=1100 + i, steps=8, shift=3.0,
                               random_seed=False, gallery_images=[], api_name="/generate")
        dst = os.path.join(OUT, f"bg_{name}.png"); shutil.copy(first_path(g), dst)
        log.append(dict(kind="bg", name=name, seconds=round(time.time() - t, 1), file=dst))
    except Exception as e:
        log.append(dict(kind="bg", name=name, error=f"{type(e).__name__}: {e}"))
    print(log[-1], flush=True)
json.dump(log, open(os.path.join(OUT, "log.json"), "w"), indent=2)
