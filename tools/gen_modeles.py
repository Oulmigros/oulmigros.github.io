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


def lqip(f):
    """🌫️ 02/01: تصويرة صغيرة بزاف (10px) في d.json ← تبان مضبّبة فالحين حتى تتحمّل الكبيرة."""
    try:
        import base64, io
        from PIL import Image
        im = Image.open(f).convert("RGB")
        im = im.resize((10, max(1, round(im.height * 10 / im.width))), Image.BILINEAR)
        o = io.BytesIO()
        im.save(o, "WEBP", quality=30)
        return "data:image/webp;base64," + base64.b64encode(o.getvalue()).decode()
    except Exception as e:
        print("lqip", f, e)
        return ""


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
    # 01/01 صبحي «أي تطوير تديرو للأحذية ديرو حتى للملابس»: WebP 480 (أوضح وأخف)
    garder, D = set(), []
    for n in os.listdir(IMG):
        if n.endswith(".jpg"):
            os.remove(os.path.join(IMG, n))
    for x in L:
        r = x["ref"]
        f = os.path.join(IMG, r + ".webp")
        try:
            with urllib.request.urlopen(B + "v/img/" + urllib.request.quote(r) + ".jpg?w=960", timeout=60) as rq:
                b = rq.read()
            if len(b) > 1000:
                try:
                    import io
                    from PIL import Image
                    im = Image.open(io.BytesIO(b)).convert("RGB")
                    if im.width > 480:
                        im = im.resize((480, int(im.height * 480 / im.width)), Image.LANCZOS)
                    o = io.BytesIO()
                    im.save(o, "WEBP", quality=72, method=6)
                    b = o.getvalue()
                except Exception as e:
                    print("pil", r, e)
                    b = b""
                if b:
                    with open(f, "wb") as g:
                        g.write(b)
        except Exception as e:
            print("img", r, e)
        y = dict(x)
        if os.path.isfile(f):
            with open(f, "rb") as g:
                y["h"] = hashlib.md5(g.read()).hexdigest()[:8]
            y["b"] = lqip(f)
            garder.add(r + ".webp")
        D.append(y)
    for n in os.listdir(IMG):
        if n not in garder:
            os.remove(os.path.join(IMG, n))
    with open(os.path.join(RAC, "d.json"), "w", encoding="utf-8") as g:
        json.dump({"maj": d.get("maj"), "modeles": D}, g, ensure_ascii=False, separators=(",", ":"))
    print(len(garder), "images")


# 👟 31/12 صبحي: نفس الشي لكتالوج الأحذية oulmigros.com/baskat (vb.json، رجالي / نسائي وأطفال)
RB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "baskat")


def page_b(x, video=False):
    r = html.escape(x["id"])
    lab = html.escape(x.get("label") or x["id"])
    prix = f"{int(x['prix'])} دج" if x.get("prix") else "أسعار الجملة"
    col = f" · الكرطون {int(x['colis'])} زوج" if x.get("colis") else ""
    titre = ("▶️ فيديو · " if video else "") + f"{lab} · {prix}{col}"
    img = f"{B}vb/img/{r}.jpg?w=800"
    cible = f"/baskat/?s=p#{'v-' if video else ''}{r}"
    return f"""<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titre}</title>
<meta property="og:title" content="{titre}">
<meta property="og:description" content="محمد عولمي · الأحذية بالجملة · التوصيل لـ 69 ولاية · الدفع عند الاستلام">
<meta property="og:type" content="website">
<meta property="og:url" content="https://oulmigros.com/baskat/m/{r}/{'v/' if video else ''}">
<meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image">
<meta http-equiv="refresh" content="0;url={cible}">
<script>location.replace("{cible}")</script>
</head><body><a href="{cible}">{titre}</a></body></html>
"""


def main_b():
    with urllib.request.urlopen(B + "vb.json", timeout=120) as rq:
        d = json.loads(rq.read().decode())
    L = d.get("modeles") or []
    if not L:
        print("baskat vide, rien change")
        return
    out, img = os.path.join(RB, "m"), os.path.join(RB, "i")
    if os.path.isdir(out):
        shutil.rmtree(out)
    for x in L:
        dd = os.path.join(out, x["id"])
        os.makedirs(dd, exist_ok=True)
        with open(os.path.join(dd, "index.html"), "w", encoding="utf-8") as f:
            f.write(page_b(x))
        if x.get("video"):
            os.makedirs(os.path.join(dd, "v"), exist_ok=True)
            with open(os.path.join(dd, "v", "index.html"), "w", encoding="utf-8") as f:
                f.write(page_b(x, video=True))
    os.makedirs(img, exist_ok=True)
    # ⚡ 01/01 صبحي «ثقيل خفو» + «جودة الصور ناقصة»: WebP 480px جودة 72 ← أوضح من JPEG 320 وقريب نفس الوزن. VERS يتبدّل ← كامل يتعاودو
    VERS = "v3-webp-480-72"
    fv = os.path.join(img, ".vers")
    if not os.path.isfile(fv) or open(fv).read().strip() != VERS:
        for n in os.listdir(img):
            os.remove(os.path.join(img, n))
        with open(fv, "w") as g:
            g.write(VERS)
    garder, D = {".vers"}, []
    for x in L:
        r = x["id"]
        f = os.path.join(img, r + ".webp")
        if not os.path.isfile(f):      # 👟 بزاف تصاور ← غير الجداد (التصويرة تاع نفس الـid ما تتبدلش)
            try:
                with urllib.request.urlopen(B + "vb/img/" + urllib.request.quote(r) + ".jpg?w=960", timeout=60) as rq:
                    b = rq.read()
                if len(b) > 1000:
                    try:
                        import io
                        from PIL import Image
                        im = Image.open(io.BytesIO(b)).convert("RGB")
                        if im.width > 480:
                            im = im.resize((480, int(im.height * 480 / im.width)), Image.LANCZOS)
                        o = io.BytesIO()
                        im.save(o, "WEBP", quality=72, method=6)
                        b = o.getvalue()
                    except Exception as e:
                        print("pil", r, e)
                        b = b""
                    with open(f, "wb") as g:
                        g.write(b)
            except Exception as e:
                print("img", r, e)
        y = dict(x)
        if os.path.isfile(f):
            with open(f, "rb") as g:
                y["h"] = hashlib.md5(g.read()).hexdigest()[:8]
            y["b"] = lqip(f)
            garder.add(r + ".webp")
        D.append(y)
    for n in os.listdir(img):
        if n not in garder:
            os.remove(os.path.join(img, n))
    # og.jpg = تصويرة أول موديل (المعاينة في الميسنجر)
    try:
        with urllib.request.urlopen(B + "vb/img/" + urllib.request.quote(L[0]["id"]) + ".jpg?w=800", timeout=60) as rq:
            b = rq.read()
        if len(b) > 1000:
            with open(os.path.join(RB, "og.jpg"), "wb") as g:
                g.write(b)
    except Exception as e:
        print("og", e)
    with open(os.path.join(RB, "d.json"), "w", encoding="utf-8") as g:
        json.dump({"maj": d.get("maj"), "modeles": D}, g, ensure_ascii=False, separators=(",", ":"))
    print("baskat", len(L), "modeles", len(garder), "images")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print("malabis", e)
    main_b()
