import os

# Fill each bracket (defaults shown), swap only the product words, paste as-is.
ENTRY = (
    "Swap only product and background colour. "
    "Formula: \"Studio e-commerce photo of [product + material + colour], "
    "centred hero shot filling 80% of frame, [background: seamless matte ___], "
    "[lighting: softbox 45° left, bounce card right], [angle: three-quarter, "
    "slightly above], [lens: 85mm f/8, sharp label], [style: clean minimal, "
    "true colours], soft shadow, square crop, no hands/text/props/reflections.\" "
    "Example: \"Studio e-commerce photo of a matte-black ceramic mug, centred "
    "hero shot filling 80% of frame, seamless matte warm-beige background, "
    "softbox 45° left, bounce card right, three-quarter angle slightly above, "
    "85mm f/8, sharp label, clean minimal style, true colours, soft shadow, "
    "square crop, no hands/text/props/reflections.\""
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
