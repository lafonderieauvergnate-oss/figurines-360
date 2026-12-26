# Relève le cours officiel LME (cuivre, étain) et le taux euro/dollar publiés par Westmetall.
import datetime, html, json, re, urllib.request

q = urllib.request.Request("https://www.westmetall.com/en/markdaten.php", headers={"User-Agent": "cours-metaux/1.0"})
t = urllib.request.urlopen(q, timeout=60).read().decode("utf-8", "replace")
t = re.sub(r"(?s)<(script|style).*?</\1>", " ", t)
t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
m = re.search(r"(?i)copper", t)
if not m:
    raise SystemExit("page inattendue : " + t[:600])
t = t[max(0, m.start() - 400):]
print(t[:3000])


def nombre(motif, mini, maxi):
    v = float(re.search(motif, t).group(1).replace(",", ""))
    if not mini < v < maxi:
        raise SystemExit(f"valeur improbable : {v}")
    return v


N = r"[^0-9]{0,40}?([0-9][0-9,]*[.][0-9]+)"
d = re.search(r"([0-9]{1,2})[.] ([A-Z][a-z]+) (20[0-9]{2})", t)
jour = datetime.datetime.strptime(" ".join(d.groups()), "%d %B %Y").date().isoformat()
c = {"cu": nombre(r"Copper" + N, 3000, 40000), "sn": nombre(r"Tin" + N, 8000, 150000),
     "usd": nombre(r"MTLE[^0-9]{0,10}?([0-9][.][0-9]+)", 0.7, 1.7), "date": jour}
json.dump(c, open("cours.json", "w"))
print(c)
