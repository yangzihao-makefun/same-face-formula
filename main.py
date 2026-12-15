import os

# One Formula, Same Face: a reusable AI image recipe.
# Three locks at once -- face, style, light -- carried
# by one verbatim anchor block, a fill-in template,
# the same character in three scenes, and a checklist
# that catches drift before it ships. Character: Mara,
# a night-market lantern seller with a silver streak.
# Revision: hex palette and light direction sit inside
# the lock block, so style cannot drift scene to scene.
LINE = (
    "LOCK BLOCK (paste verbatim, never paraphrase): 'Mara, 34, oval "
    "face, silver streak in black bob, left-cheek mole, amber eyes, "
    "teal work jacket; flat gouache storybook style, ink outlines, "
    "palette #0F4C5C/#E36414/#FBF3E4; warm lantern key light from "
    "camera-left, cool blue fill, soft shadows'. TEMPLATE: '[LOCK "
    "BLOCK], [scene], [action], [expression], [shot size], seed [N], "
    "reference image [Mara sheet], negative: different face, new "
    "hairstyle, outfit change, extra fingers, text'. THREE SCENES, "
    "same lock: 1) 'Mara lighting paper lanterns at her night-market "
    "stall, smiling, medium shot'; 2) 'Mara carrying a lantern "
    "through rainy alley, determined, wide shot'; 3) 'Mara drinking "
    "tea at dawn by the harbour, tired grin, close-up'. CHECKLIST: "
    "mole on left cheek? silver streak same side? jacket teal, not "
    "green? light still warm-left/cool-fill? palette inside the three "
    "hexes? Any no: raise reference weight, restate the lock block, "
    "re-render -- never patch a drifted face."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)


if __name__ == "__main__":
    main()
