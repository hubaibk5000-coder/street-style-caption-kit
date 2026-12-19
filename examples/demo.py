"""Run: PYTHONPATH=src python3 examples/demo.py"""
from street_style_caption_kit.core import generate_all
for r in generate_all(["black flared pants", "dark top"], occasion="evening").values():
    print(r["platform"], "->", r["caption"].replace("\n", " | "))
