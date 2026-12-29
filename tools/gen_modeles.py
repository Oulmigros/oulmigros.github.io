"""صفحة صغيرة لكل موديل (malabis/m/MLB-N/) باش البارطاج يبيّن في الميسنجر تصويرة الموديل وسومتو،
ومن بعد يحوّل للكتالوج (#MLB-N يتحل مكبّر). يتعاود كل نص ساعة (GitHub Actions) من v.json تاع البوت."""
import hashlib
import html
import json
import os
import shutil
import urllib.request

B = "https://suivikazitour01.pythonanywhere.com/crm/"
RAC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "malabis")
OUT = os.path.join(RAC, "m")
IMG = os.path.join(RAC, "i")


def page(x, video=False):
    r = html.escape(x["ref"])
    prix = f"{int(x['prix'])} دج للحبة" if x.get("prix") else "أسعار الجملة"
    titre = ("▶️ فيديو · " if video else "") + f"{r} · {prix}"
    img = f"{B}v/img/{r}.jpg?w=800"
    cible = f"/malabis/?s=p#{'v-' if video else ''}{r}"
    return f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta property="og:title" content="{titre}">
<meta property="og:description" content="محمد عولمي · الملابس بالجملة · التوصيل لـ 69 ولاية · الدفع عند الاستلام">
<meta property="og:type" content="website">
<meta property="og:url" content="https://oulmigros.com/malabis/m/{r}/{'v/' if video else ''}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="refresh" content="0;url={cible}">
<script>location.replace("{cible}")</script>
</head><body><a href="{cible}">{titre}</a></body></html>
"""


def main():
    with urllib.request.urlopen(B + "v.json", timeout=60) as rq:
        d = json.loads(rq.read().decode())
    L = d.get("modeles") or []
    if not L:
        print("vide, rien change")
        return
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    for x in L:
        dd = os.path.join(OUT, x["ref"])
        os.makedirs(dd, exist_ok=True)
        with open(os.path.join(dd, "index.html"), "w", encoding="utf-8") as f:
            f.write(page(x))
        if x.get("video"):
            os.makedirs(os.path.join(dd, "v"), exist_ok=True)
            with open(os.path.join(dd, "v", "index.html"), "w", encoding="utf-8") as f:
                f.write(page(x, video=True))
    print(len(L), "pages")
    # نسخة محلية (GitHub) تاع الليستة + التصاور الصغار ← الكتالوج يبان طول بلا ما يستنى البوت
    os.makedirs(IMG, exist_ok=True)
    garder, D = set(), []
    for x in L:
        r = x["ref"]
        f = os.path.join(IMG, r + ".jpg")
        try:
            with urllib.request.urlopen(B + "v/img/" + urllib.request.quote(r) + ".jpg?w=480", timeout=60) as rq:
                b = rq.read()
            if len(b) > 1000:
                with open(f, "wb") as g:
                    g.write(b)
        except Exception as e:
            print("img", r, e)
        y = dict(x)
        if os.path.isfile(f):
            with open(f, "rb") as g:
                y["h"] = hashlib.md5(g.read()).hexdigest()[:8]
            garder.add(r + ".jpg")
        D.append(y)
    for n in os.listdir(IMG):
        if n not in garder:
            os.remove(os.path.join(IMG, n))
    with open(os.path.join(RAC, "d.json"), "w", encoding="utf-8") as g:
        json.dump({"maj": d.get("maj"), "modeles": D}, g, ensure_ascii=False, separators=(",", ":"))
    print(len(garder), "images")


if __name__ == "__main__":
    main()
