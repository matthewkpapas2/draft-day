import json, urllib.request, urllib.parse, time, sys, os
cats=json.load(open('cats.json'))
out=json.load(open('data.json')) if os.path.exists('data.json') else {}
for c,v in cats.items():
    prev={t:n for t,e,n in out.get(c,{}).get("items",[])}
    items=[]
    for title,em in v["items"]:
        n=prev.get(title)
        tries=0
        while n is None and tries<6:
            t=urllib.parse.quote(title.replace(' ','_'),safe='')
            url=f"https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/{t}/monthly/20250101/20251231"
            try:
                req=urllib.request.Request(url,headers={"User-Agent":"draft-day-prototype/0.1 (student game prototype)"})
                d=json.load(urllib.request.urlopen(req,timeout=20))
                n=sum(i["views"] for i in d["items"])
            except urllib.error.HTTPError as e:
                if e.code==429: time.sleep(3*(tries+1)); tries+=1
                else: print("FAIL",title,e.code,file=sys.stderr); break
            time.sleep(0.4)
        items.append([title,em,n])
    out[c]={"emoji":v["emoji"],"items":items}
    json.dump(out,open('data.json','w'),ensure_ascii=False)
