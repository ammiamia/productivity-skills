"""Offline shortlist of reviewed TikTok posts."""
import sys, json, re
from pathlib import Path
from datetime import date

def read(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))

def select(rows, history):
    seen = set(map(str, history))
    pool, skipped, picks = [], [], []
    for c in rows:
        link = c.get("url", "")
        try:
            match = re.match(r"https://(?:www\.)?tiktok\.com/@[^/?]+/video/(\d+)(?:[/?#]|$)", link)
            if not match or c["kind"] != "physical" or c["seen"] is not True:
                raise ValueError("需实物、原帖及原片")
            key = match[1]
            if key in seen:
                raise ValueError("已采用")
            if not all(c[k].strip() for k in ("market","product","commerce","hook","need","signal")):
                raise ValueError("缺核验信息")
            posted, signal, observed = [date.fromisoformat(c[k]) for k in ("posted","signal_date","observed")]
            age = (date.today()-signal).days
            if not posted <= signal <= observed <= date.today() or age >= 30:
                raise ValueError("信号过期或日期异常")
            s = c["scores"]
            if len(s)!=4 or any(type(i)!=int or not 0<=i<=5 for i in s) or min(s[:3])<3:
                raise ValueError("评分不足或无效")
            pool.append(dict(c,id=key,score=sum(s),window=7 if age<7 else 30))
        except (KeyError, ValueError, TypeError, AttributeError) as exc:
            skipped.append([link,str(exc)])
    products = set()
    for c in sorted(pool,key=lambda x:(x["window"],x["market"]!="US",-x["score"])):
        name = c["product"].strip().casefold()
        if c["id"] in seen or name in products:
            skipped.append([c["url"],"重复"])
            continue
        seen.add(c["id"])
        products.add(name)
        picks.append(c)
    return {"shortlist":picks[:3],"reserve":picks[3:],"skipped":skipped}

if __name__=="__main__":
    print(json.dumps(select(*map(read,sys.argv[1:])),ensure_ascii=True,indent=2))
