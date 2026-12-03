"""Derleme sirasinda tam Kur'an verisini (Arapca + Turkce Diyanet meali + Ingilizce) indirir
ve www/quran.json olarak uygulamanin icine gomer. Basarisiz olursa uygulama ilk acilista internetten ceker."""
import json, re, sys, time, urllib.request

BASE = "https://api.alquran.cloud/v1/quran/"

def get(ed):
    for i in range(5):
        try:
            req = urllib.request.Request(BASE + ed, headers={"User-Agent": "hafiz-yusuf-build"})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read().decode("utf-8"))["data"]
        except Exception as e:
            print("tekrar deneniyor", ed, e)
            time.sleep(3 * (i + 1))
    raise RuntimeError("indirilemedi: " + ed)

def strip(w):
    return re.sub("[\u064B-\u065F\u0670]", "", w)

def conv(ar, tr, en):
    surahs = [{"n": s["number"], "name": s["name"], "en": s["englishName"],
               "ent": s["englishNameTranslation"], "ty": s["revelationType"], "c": len(s["ayahs"])}
              for s in ar["surahs"]]
    ayahs = []
    for i, s in enumerate(ar["surahs"]):
        for k, a in enumerate(s["ayahs"]):
            x = a["text"]
            if s["number"] not in (1, 9) and k == 0:
                w = x.split(" ")
                if len(w) > 4 and strip(w[0]) == "بسم":
                    x = " ".join(w[4:])
            ayahs.append([a["number"], s["number"], a["numberInSurah"], a.get("juz", 0), x,
                          tr["surahs"][i]["ayahs"][k]["text"], en["surahs"][i]["ayahs"][k]["text"]])
    return {"surahs": surahs, "ayahs": ayahs}

try:
    ar, tr, en = get("quran-uthmani"), get("tr.diyanet"), get("en.sahih")
    db = conv(ar, tr, en)
    assert len(db["surahs"]) == 114 and len(db["ayahs"]) == 6236, (len(db["surahs"]), len(db["ayahs"]))
    with open("www/quran.json", "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, separators=(",", ":"))
    print("quran.json hazir:", len(db["ayahs"]), "ayet")
except Exception as e:
    print("UYARI: veri gomulemedi, uygulama internetten yukleyecek:", e)
    sys.exit(0)
