"""Core caption generation and flag-risk word checking. No dependencies."""
from __future__ import annotations
import re

PLATFORMS=("tiktok","youtube","instagram","facebook")
# Words that focus on the body or sensationalise a look. Fashion platforms can
# age-restrict or limit recommendation for this framing, so creators who want
# outfit-focused copy should avoid them.
RISKY_WORDS={
 "stunning":"sensational","insane":"sensational","sexy":"body-focused",
 "hot":"body-focused","curvy":"body-focused","body":"body-focused",
 "figure":"body-focused","legs":"body-focused","chest":"body-focused",
 "bikini":"swimwear","swimsuit":"swimwear","pool":"swimwear context",
 "revealing":"body-focused","tight":"body-focused","mini skirt":"short-hem framing",
}
CTA="Rate this outfit 1-10?"
def _clean(words):
    seen=[]
    for w in words:
        w=" ".join(str(w).strip().lower().split())
        if w and w not in seen: seen.append(w)
    return seen
def _title(words): return " ".join(w.title() for w in words)
def _tags(words, platform):
    tags=["#streetstyle","#outfitideas","#streetstyledaily"]
    for w in words:
        t="#"+re.sub(r"[^a-z0-9]","",w)
        if len(t)>2 and t not in tags: tags.append(t)
    if platform=="youtube": tags.append("#Shorts")
    if platform=="tiktok": tags.append("#fashiondaily")
    return tags[:7]
def check_text(text):
    """Return list of {word, reason} for risky words found in text."""
    low=" "+re.sub(r"[^a-z ]"," ",text.lower())+" "
    return [{"word":w,"reason":r} for w,r in RISKY_WORDS.items() if f" {w} " in low or f" {w}s " in low]
def generate(outfit, platform="tiktok", occasion="street", cta=CTA):
    """Generate one platform caption/title dict from outfit keywords.

    outfit: iterable of keywords, e.g. ["grey co-ord","white sneakers"]
    Returns dict with platform, title, caption, hashtags, warnings.
    """
    platform=platform.lower()
    if platform not in PLATFORMS: raise ValueError(f"platform must be one of {PLATFORMS}")
    words=_clean(outfit)
    if not words: raise ValueError("at least one outfit keyword is required")
    main=_title(words[:2]); tags=_tags(words,platform); tagstr=" ".join(tags)
    if platform=="youtube":
        title=f"{main} Outfit Idea | {occasion.title()} Style #Shorts" if occasion!="street" else f"{main} Outfit Idea | Street Style #Shorts"
        caption=f"{main} — a clean {occasion} look. {cta}\n{tagstr}"
    elif platform=="tiktok":
        title=f"{main} street look"
        caption=f"{main} street look ✨ {cta} {tagstr}"
    elif platform=="instagram":
        title=f"{main} look"
        caption=f"{main}, clean and simple ✨ Would you wear this look?\n{tagstr}"
    else:
        title=f"{main} look"
        caption=f"{main} — clean {occasion} style. {cta} 👇\n{tagstr}"
    warnings=check_text(title+" "+caption+" "+" ".join(words))
    return {"platform":platform,"title":title,"caption":caption,"hashtags":tags,"warnings":warnings}
def generate_all(outfit, occasion="street"):
    return {p:generate(outfit,p,occasion) for p in PLATFORMS}
