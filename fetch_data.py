import json, os, urllib.request, datetime, time
from pathlib import Path

# 东方财富指数日K接口。399006 为深市指数，H30269 为中证指数。
API = "https://push2his.eastmoney.com/api/qt/stock/kline/get"
HEADERS = {"User-Agent":"Mozilla/5.0","Referer":"https://quote.eastmoney.com/"}

def fetch(secid, name):
    params = "secid={}&klt=101&fqt=0&lmt=1200&end=20500101&iscca=1&fields1=f1%2Cf2%2Cf3%2Cf4%2Cf5%2Cf6&fields2=f51%2Cf52%2Cf53%2Cf54%2Cf55%2Cf56%2Cf57%2Cf58%2Cf59%2Cf60%2Cf61".format(secid)
    req=urllib.request.Request(API+"?"+params,headers=HEADERS)
    with urllib.request.urlopen(req,timeout=25) as resp: data=json.loads(resp.read().decode("utf-8"))
    klines=(data.get("data") or {}).get("klines") or []
    out={}
    for line in klines:
        p=line.split(",")
        if len(p)>=3:
            try: out[p[0]]=float(p[2])
            except ValueError: pass
    if not out: raise RuntimeError("指数 {} ({}) 未返回日线数据".format(name,secid))
    return out

def main():
    growth=fetch("0.399006","创业板指")
    dividend=fetch("2.H30269","中证红利低波动")
    dates=sorted(set(growth)&set(dividend))
    history=[{"date":d,"growth":growth[d],"dividend":dividend[d],"ratio":growth[d]/dividend[d]} for d in dates if dividend[d]]
    if not history: raise RuntimeError("两只指数没有共同交易日期，请检查指数代码/数据源")
    path=Path("data.json")
    old=[]
    if path.exists():
        try: old=json.loads(path.read_text(encoding="utf-8")).get("history",[])
        except Exception: old=[]
    merged={x["date"]:x for x in old if "date" in x}
    merged.update({x["date"]:x for x in history})
    final=sorted(merged.values(),key=lambda x:x["date"])[-1200:]
    payload={"updated_at":datetime.datetime.now(datetime.timezone.utc).astimezone().isoformat(timespec="minutes"),"source":"Eastmoney","history":final}
    path.write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding="utf-8")
    latest=final[-1]
    print("Saved {} daily rows; latest={} ratio={:.5f}".format(len(final),latest["date"],latest["ratio"]))

if __name__=="__main__": main()
