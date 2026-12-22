# -*- coding: utf-8 -*-
"""O site novo do ExplorerFocus (22/12/2026). As páginas já vêm feitas, nas 19 línguas, de Marketing\\ExplorerFocus\\Docs\\pagina-nova (gerar.py --final e instalar.py):
aqui não se traduz nada. O .cmd de publicar põe a versão no index.html da raiz e corre este programa, que:
  1. leva essa versão a todas as outras páginas (index.html e everything.html de cada língua);
  2. refaz o sitemap.xml.
O programa antigo, que traduzia o index.html com os i18n, está no git, antes desta data. ⛔ Os i18n/*.js continuam a ser a fonte das caixas da lista completa: não se apagam."""
import datetime, io, os, re, sys
sys.stdout.reconfigure(encoding="utf-8")
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://intrepidparallel.com/explorerfocus/"
PASTAS = ["", "pt", "br", "es", "fr", "it", "de", "el", "tr", "pl", "uk", "he", "ru", "ar", "hi", "zh", "zh-tw", "ja", "ko"]
SOLTAS = ["privacy.html", "dropbox-flow.html", "legal.html", "terms.html"]
ler = lambda p: io.open(p, encoding="utf-8", newline="").read()
raiz = ler(os.path.join(RAIZ, "index.html"))
m = re.search(r'softwareVersion": "(\d+\.\d+\.\d+)', raiz)
if not m or 'class="lang-picker"' not in raiz: sys.exit("[ERRO] o index.html da raiz nao e o da pagina nova")
V = m.group(1); mudadas = 0
for pasta in PASTAS:
    for pagina in ("index.html", "everything.html"):
        p = os.path.join(RAIZ, pasta, pagina)
        if not os.path.isfile(p): sys.exit("[ERRO] falta " + p)
        t = ler(p); n = re.sub(r'(softwareVersion": ")\d+\.\d+\.\d+', r"\g<1>" + V, t); n = re.sub(r"(ExplorerFocus v)\d+\.\d+\.\d+(?=<)", r"\g<1>" + V, n)
        if pagina == "index.html": n = re.sub(r'(<p class="nota">v)\d+\.\d+\.\d+(?= )', r"\g<1>" + V, n)
        if n.count(V) < (3 if pagina == "index.html" else 2): sys.exit("[ERRO] a versao nao entrou em " + p)
        if n != t: io.open(p, "w", encoding="utf-8", newline="").write(n); mudadas += 1
hoje = datetime.date.today().isoformat(); L = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
um = lambda u, f, p: L.append(f"  <url><loc>{BASE}{u}</loc><lastmod>{hoje}</lastmod><changefreq>{f}</changefreq><priority>{p}</priority></url>")
for pasta in sorted(PASTAS): um(pasta + "/" if pasta else "", "weekly", "1.0" if not pasta else "0.8")
for pasta in sorted(PASTAS): um((pasta + "/" if pasta else "") + "everything.html", "weekly", "0.6")
for f in SOLTAS: um(f, "yearly", "0.3")
L.append("</urlset>"); io.open(os.path.join(RAIZ, "sitemap.xml"), "w", encoding="utf-8", newline="").write("\n".join(L) + "\n")
print("OK: a versao %s em %d paginas (%d mudadas), e o sitemap com %d enderecos" % (V, 2 * len(PASTAS), mudadas, len(L) - 3))
