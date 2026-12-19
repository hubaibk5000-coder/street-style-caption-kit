# street-style-caption-kit

Safe outfit captions for short-form fashion creators. Generate platform-specific
titles, captions and hashtags for **TikTok, YouTube Shorts, Instagram and
Facebook** from outfit keywords — plus a checker that warns about body-focused
or sensational words that can trigger age-guideline / recommendation limits on
fashion content. Pure Python, **zero dependencies**.

Built for a real daily workflow: posting two street-style outfit videos a day
across four platforms, where every caption must talk about the *clothes*, not
the body, and must differ per platform.

## Install

```bash
pip install .
# or run without installing:
PYTHONPATH=src python3 -m street_style_caption_kit "grey co-ord" "white sneakers"
```

## Usage

```bash
street-style-caption-kit "grey co-ord" "white sneakers"
street-style-caption-kit "black flared pants" --platform youtube --occasion evening
street-style-caption-kit "orange striped sweater" jeans --json
# Check your own words before posting:
street-style-caption-kit --check "stunning swimsuit look"   # exits 1 with warnings
```

Example output:

```text
[youtube] Grey Co-ord White Sneakers Outfit Idea | Street Street Style #Shorts
...
```

## Python API

```python
from street_style_caption_kit import generate, check_text
print(generate(["grey co-ord", "white sneakers"], "tiktok"))
print(check_text("stunning look"))  # [{'word': 'stunning', 'reason': 'sensational'}]
```

## Why the word checker?

Fashion pages get flagged when captions focus on the body instead of the
outfit. `check_text` flags sensational/body-focused/swimwear terms so creators
can rewrite before posting. It is a helper, not a guarantee of platform
approval — always follow each platform's policies.

## Tests

```bash
python3 -m pytest tests/   # or: python3 -m unittest discover -s tests
```

## License

MIT — see [LICENSE](LICENSE). Contributions welcome, see
[CONTRIBUTING.md](CONTRIBUTING.md).
