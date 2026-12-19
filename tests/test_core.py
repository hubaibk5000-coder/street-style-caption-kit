import sys, pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parents[1]/"src"))
from street_style_caption_kit import check_text, generate
from street_style_caption_kit.core import generate_all
def test_all_platforms():
    r=generate_all(["grey co-ord","white sneakers"])
    assert set(r)=={"tiktok","youtube","instagram","facebook"}
    assert "#Shorts" in r["youtube"]["caption"]
    assert all(not v["warnings"] for v in r.values())
def test_risky_words_flagged():
    w=check_text("Stunning sexy swimsuit look")
    words={x["word"] for x in w}
    assert {"stunning","sexy","swimsuit"} <= words
def test_safe_text_clean():
    assert check_text("Black flared pants street look") == []
def test_bad_platform():
    try:
        generate(["jeans"],"myspace"); assert False
    except ValueError: pass
def test_empty_outfit():
    try:
        generate([]); assert False
    except ValueError: pass
