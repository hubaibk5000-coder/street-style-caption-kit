"""Command line interface: street-style-caption-kit grey co-ord sneakers"""
from __future__ import annotations
import argparse, json, sys
from .core import check_text, generate, generate_all, PLATFORMS
def main(argv=None):
    p=argparse.ArgumentParser(prog="street-style-caption-kit",description="Safe outfit captions for TikTok, YouTube, Instagram and Facebook.")
    p.add_argument("outfit",nargs="+",help="outfit keywords, e.g. 'grey co-ord' 'white sneakers'")
    p.add_argument("--platform",choices=[*PLATFORMS,"all"],default="all")
    p.add_argument("--occasion",default="street")
    p.add_argument("--json",action="store_true",help="output JSON")
    p.add_argument("--check",action="store_true",help="only check the words for flag-risk terms")
    a=p.parse_args(argv)
    if a.check:
        w=check_text(" ".join(a.outfit))
        print(json.dumps(w,indent=2) if a.json else ("OK: no risky words" if not w else "\n".join(f"WARN {x['word']}: {x['reason']}" for x in w)))
        return 1 if w else 0
    result=generate_all(a.outfit,a.occasion) if a.platform=="all" else {a.platform:generate(a.outfit,a.platform,a.occasion)}
    if a.json: print(json.dumps(result,indent=2,ensure_ascii=False))
    else:
        for r in result.values():
            print(f"[{r['platform']}] {r['title']}\n{r['caption']}")
            for w in r["warnings"]: print(f"  WARN {w['word']}: {w['reason']}")
            print()
    return 0
if __name__=="__main__": sys.exit(main())
