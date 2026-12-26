# Relève chaque jour le prix HT au kilo de la grenaille BR88S affiché par Outil'Or.
import datetime, html, json, re, urllib.request

U = "https://www.boutique-outilor.com/alliages-grenaille/5320-bronze-br88s-grenaille-jaune-s-oxydation-1080c-71000004.html"
q = urllib.request.Request(U, headers={"User-Agent": "Mozilla/5.0 (compatible; cours-metaux/1.0)"})
p = urllib.request.urlopen(q, timeout=60).read().decode("utf-8", "replace")
p = re.sub(r"(?s)<(script|style).*?</\1>", " ", p)
p = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", p)))
v = float(re.search(r"([0-9]+[,.][0-9]{2}) ?€ ?HT", p[p.index("BR88S"):]).group(1).replace(",", "."))
if not 8 < v < 120:
    raise SystemExit(f"prix improbable : {v}")
json.dump({"br": v, "brd": datetime.date.today().isoformat()}, open("cours.json", "w"))
print(v)
