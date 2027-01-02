#!/usr/bin/env python3
"""Monta o site. Uso: python3 -I fonte/construir.py            (gera as páginas na raiz do repositório)
                     python3 -I fonte/construir.py --previa DIR (cópia navegável com links relativos)
Cada texto é um arquivo em fonte/conteudos/<endereco>.html: 1ª linha JSON, depois '---', depois o HTML.
{{wa:mensagem}} vira link do WhatsApp. Lista, sitemap e 'leia também' são atualizados sozinhos."""
import re, json, sys, html, hashlib, shutil, urllib.parse, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
F = R / "fonte"
SITE = "https://isabellypugione.com.br"
CFG = json.loads((F / "config.json").read_text(encoding="utf-8"))
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()
wa = lambda m: "https://wa.me/5531972480675?text=" + urllib.parse.quote(m)
esc = lambda t: html.escape(t, quote=True)
def data(d):
    a, m, x = d.split("-"); return f"{int(x)} de {MESES[int(m)-1]} de {a}"
def ler(p):
    cab, corpo = p.read_text(encoding="utf-8").split("\n---\n", 1)
    d = json.loads(cab); d["corpo"] = corpo; d["slug"] = p.stem
    for c in ("titulo", "title", "desc", "data", "resumo", "wa"):
        if not d.get(c): sys.exit(f"{p.name}: falta '{c}'")
    if len(d["title"]) > 65: print("aviso: title longo", p.name, len(d["title"]))
    if len(d["desc"]) > 165: print("aviso: desc longa", p.name, len(d["desc"]))
    return d
css = (R / "styles.css").read_text(encoding="utf-8")
V = hashlib.sha1(css.encode()).hexdigest()[:8]
corpo_home = (F / "home/body.part").read_text(encoding="utf-8")
ICONES = re.search(r"<svg width=\"0\".*?</svg>\s*\n", corpo_home, re.S).group(0)
textos = sorted((ler(p) for p in (F / "conteudos").glob("*.html")), key=lambda d: (d["data"], d["slug"]), reverse=True)
paginas = [ler(p) for p in (F / "paginas").glob("*.html")]

def moldura(url, title, desc, tipo, ld, miolo, msg, js=(), capa="/img/compartilhar-v2.jpg"):
    scripts = "".join(f'<script src="/{j}" defer></script>\n' for j in ("script.js", *js))
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#6B3A22">
<meta property="og:type" content="{tipo}">
<meta property="og:locale" content="pt_BR">
<meta property="og:site_name" content="Isabelly Pugione">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{SITE}{url}">
<meta property="og:image" content="{SITE}{capa}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico?v=2" sizes="any">
<link rel="icon" type="image/svg+xml" href="/img/favicon.svg?v=2">
<link rel="apple-touch-icon" href="/img/favicon-180.png?v=2">
<link rel="preload" href="/fonts/epilogue-900.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/styles.css?v={V}">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":ld}, ensure_ascii=False)}</script>
</head>
<body>
{ICONES}<header class="topo"><div class="wrap"><a class="marca" href="/" aria-label="Isabelly Pugione, início"><img src="/img/logo.svg" alt="Isabelly Pugione" width="824" height="102"></a>
<nav class="menu" aria-label="Menu principal"><a href="/#servicos">Serviços</a><a href="/#resultados">Resultados</a><a href="/conteudos/">Conteúdos</a><a href="/raio-x">Raio-x grátis</a><a href="/#kit">Kit</a></nav>
<a class="btn b-ambar" aria-label="Conversar no WhatsApp" href="{wa(msg)}" target="_blank" rel="noopener"><svg><use href="#i-wa"/></svg><span>Conversar</span></a><details class="menu-cel"><summary aria-label="Abrir o menu"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary><nav aria-label="Menu do celular"><a href="/#servicos">Serviços</a><a href="/#resultados">Resultados</a><a href="/raio-x">Raio-x grátis</a><a href="/conteudos/">Conteúdos</a><a href="/#sobre">Sobre</a><a href="/#kit">Kit</a></nav></details></div><div class="tocando" aria-hidden="true"><i id="progresso"></i></div></header>
<main class="texto">
{miolo}
</main>
{rodape()}
{scripts}</body>
</html>
"""
def rodape():
    r = re.search(r'<footer class="rodape">.*?</footer>', corpo_home, re.S).group(0)
    r = r.replace('src="img/', 'src="/img/').replace('href="#', 'href="/#').replace('href="politica.html"', 'href="/politica"')
    return re.sub(r"\{\{wa:(.*?)\}\}", lambda m: wa(m.group(1)), r)
def migalha(url, *itens):
    ld = {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": SITE + (u or url)} for i, (n, u) in enumerate((("Início", "/"), *itens))]}
    h = ' <span aria-hidden="true">/</span> '.join(f'<a href="{u}">{n}</a>' if u else f"<span>{n}</span>" for n, u in (("Início", "/"), *itens))
    return ld, f'<nav class="migalha" aria-label="Você está em">{h}</nav>'
AUTORA = {"@type": "Person", "@id": SITE + "/#isabelly", "name": "Isabelly Pugione", "url": SITE + "/", "jobTitle": "Estrategista de marketing para escolas de música", "sameAs": ["https://www.instagram.com/isabelly_pugione/"]}
def foto_lista(t):
    b = t.get("foto_lista")
    return f'<img src="/img/banco/{b[0]}.webp" alt="{esc(b[1])}" width="1600" height="900" loading="lazy" decoding="async">' if b else foto(t, "(max-width:760px) 92vw, 400px")
def cartoes(ts):
    return '<div class="lista-txt">' + "".join(f'<a href="/conteudos/{t["slug"]}">{foto_lista(t)}<small>{esc(t["tema"])} · {t["minutos"]} min</small><h3>{esc(t["titulo"])}</h3><span>{esc(t["resumo"])}</span></a>' for t in ts) + "</div>"
CHAMADAS = {
 "raio-x": ("O que está travando a sua escola?", "Responda 10 perguntas rápidas e veja na hora por onde começar. É grátis.", '<a class="btn b-preto" href="/raio-x">Fazer o raio-x grátis</a>'),
 "mentoria": ("Quer organizar isso com ajuda?", "Na mentoria, estruturamos a escola inteira com você em 3 meses, com reunião a cada 15 dias.", '<a class="btn b-preto" href="/mentoria-para-escola-de-musica">Conhecer a mentoria</a>'),
 "kit": ("Prefere começar sozinho?", "O Kit Matrículas Abertas traz 30 dias de conteúdo pronto para atrair alunos pelo Instagram.", '<a class="btn b-preto" href="/#kit">Ver o kit</a>'),
}
def chamada(tipo, msg):
    t, p, b = CHAMADAS[tipo]
    return f'<section class="chamada"><div class="wrap"><h2>{t}</h2><p class="lead">{p}</p><div class="acoes">{b}<a class="link" href="{wa(msg)}" target="_blank" rel="noopener">Falar comigo no WhatsApp →</a></div></div></section>'
SERVICOS = [
 ("Call de Posicionamento", "60 minutos para descobrir o que trava as matrículas.", "/marketing-para-escola-de-musica"),
 ("Palco Start", "O seu Instagram pronto para receber aluno em 15 dias úteis.", "/marketing-para-escola-de-musica"),
 ("Gestão do Instagram", "Estratégia, roteiros, edição de vídeos e posts todo mês.", "/marketing-para-escola-de-musica"),
 ("Tráfego pago", "Anúncios para quem procura aula de música agora.", "/marketing-para-escola-de-musica"),
 ("Mentoria para escolas", "A escola inteira organizada em 3 meses.", "/mentoria-para-escola-de-musica"),
 ("Kit Matrículas Abertas", "30 dias de conteúdo pronto, para fazer sozinho. R$ 47.", "/#kit"),
]
def servicos():
    return '<section class="ajudo"><div class="wrap"><h2>O que eu faço pela sua escola</h2><ul>' + "".join(f'<li><a href="{u}"><b>{n}</b><span>{d}</span></a></li>' for n, d, u in SERVICOS) + "</ul></div></section>"
MEIO = {
 "raio-x": ("Não sabe por onde começar?", "O raio-x grátis mostra em 10 perguntas o que mais trava a sua escola.", "/raio-x", "Fazer o raio-x"),
 "mentoria": ("Isso trava na sua escola?", "Na mentoria, a gente organiza essa parte com você, com reunião a cada 15 dias.", "/mentoria-para-escola-de-musica", "Conhecer a mentoria"),
 "kit": ("Quer o conteúdo pronto?", "O Kit Matrículas Abertas traz 30 dias de posts, roteiros e legendas por R$ 47.", "/#kit", "Ver o kit"),
}
PRODUTOS = {
 "kit": {"nome": "Kit Matrículas Abertas", "img": "/img/kit-capa-47.webp", "dim": (760, 640), "alt": "Capa do Kit Matrículas Abertas, em forma de disco, com o preço de R$ 47", "itens": ["Calendário com o que postar em 30 dias", "Roteiros de vídeo e legendas prontas", "Modelos no Canva para editar"], "preco": "R$ 47", "nota": "pagamento único", "url": "/#kit", "botao": "Ver tudo o que vem"},
 "mentoria": {"nome": "Mentoria para escolas", "img": "/img/sorriso-560.webp", "dim": (560, 782), "alt": "Isabelly Pugione sorrindo", "itens": ["Diagnóstico e auditoria do processo da escola", "Roteiro de atendimento e tabela de planos", "Reunião a cada 15 dias, por 3 meses"], "preco": "", "nota": "Atendimento individual, com Isabelly e Nathan", "url": "/mentoria-para-escola-de-musica", "botao": "Ver como funciona"},
}
def vitrine(t):
    p = PRODUTOS.get(t.get("produto", ""))
    if not p: return ""
    k = t["produto"]
    if k == "kit" and CFG["checkout_kit"]: acao, rot, nota = CFG["checkout_kit"], "Comprar o kit", p["nota"] + ", acesso na hora"
    elif k == "kit": acao, rot, nota = wa(f'Oi, Isabelly! Li o texto "{t["titulo"]}" e quero entrar na lista de espera do Kit Matrículas Abertas.'), "Entrar na lista de espera", p["nota"] + ", abre em breve"
    else: acao, rot, nota = wa(f'Oi, Isabelly! Li o texto "{t["titulo"]}" e quero conversar sobre a mentoria.'), "Falar sobre a mentoria", p["nota"]
    preco = f'<p class="v-preco"><b>{p["preco"]}</b> {nota}</p>' if p["preco"] else f'<p class="v-preco">{nota}</p>'
    return f'<aside class="vitrine v-{k}"><img src="{p["img"]}" alt="{esc(p["alt"])}" width="{p["dim"][0]}" height="{p["dim"][1]}" loading="lazy" decoding="async"><div><p class="v-gancho">{t["venda"]}</p><h2>{p["nome"]}</h2><ul>' + "".join(f"<li>{i}</li>" for i in p["itens"]) + f'</ul>{preco}<div class="v-acoes"><a class="btn b-terra" href="{acao}" target="_blank" rel="noopener">{rot}</a><a class="link" href="{p["url"]}">{p["botao"]}</a></div></div></aside>'
def cita(h, t):
    fs = {x["id"]: x["cita"] for x in t.get("fontes", [])}
    return re.sub(r"\{\{f:(.*?)\}\}", lambda m: f'<a class="cita" href="#f-{m.group(1)}">({fs[m.group(1)]})</a>', h)
def arte(h, t):
    def ft(m):
        arq_ = R / f"img/banco/{m.group(1)}.webp"
        if not arq_.exists(): print("aviso: foto que não existe:", m.group(1)); return ""
        return f'<figure class="foto"><img src="/img/banco/{m.group(1)}.webp" alt="{esc(m.group(2))}" width="1600" height="900" loading="lazy" decoding="async"><figcaption>{m.group(3)} Foto: Canva.</figcaption></figure>'
    h = re.sub(r"\{\{foto:(.*?)\|(.*?)\|(.*?)\}\}", ft, h)
    return re.sub(r"\{\{arte:(\d)\|(.*?)\|(.*?)\}\}", lambda m: f'<figure class="arte"><img src="/img/textos/{t["slug"]}-{m.group(1)}.webp?v=2" alt="{esc(m.group(2))}" width="1080" height="1350" loading="lazy" decoding="async"><figcaption>{m.group(3)}</figcaption></figure>', h)
def foto(t, tam, pre=False):
    a, pos = t["foto"]; s_ = t["slug"]
    return f'<img src="/img/textos/{s_}-480.webp" srcset="/img/textos/{s_}-480.webp 480w, /img/textos/{s_}.webp 800w" sizes="{tam}" alt="{esc(a)}" width="800" height="1000" style="object-position:{pos}"' + (' fetchpriority="high">' if pre else ' loading="lazy" decoding="async">')
RECORTE = {"contrato-de-aula-de-musica": "gravata", "como-atrair-alunos-para-escola-de-musica": "gimbal", "como-evitar-que-alunos-de-musica-desistam": "agachada", "mei-para-professor-de-musica-2027": "blazer-v2", "quanto-cobrar-por-aula-de-musica": "notebook", "roteiro-de-whatsapp-para-escola-de-musica": "celular"}
ALT = {"agachada": "Isabelly Pugione agachada, de camisa branca, gravata vinho e tênis, sorrindo", "gravata": "Isabelly Pugione de blazer, segurando a ponta da gravata", "notebook": "Isabelly Pugione deitada no estúdio, com notebook e livros"}
def abertura(t):
    n = t.get("recorte") or RECORTE.get(t["slug"])
    if not n: return foto(t, "(max-width:760px) 92vw, 340px", True)
    return f'<img class="recorte r-{n}" src="/img/recorte/{n}-m.webp" srcset="/img/recorte/{n}-m.webp {750 if n == "notebook" else 500}w, /img/recorte/{n}.webp { {"notebook": 1500, "agachada": 884}.get(n, 1000) }w" sizes="(max-width:760px) 84vw, 420px" alt="{esc(ALT.get(n) or t["foto"][0])}" fetchpriority="high">'
def meio(m):
    t, d, u, b = MEIO[m.group(1)]
    return f'<aside class="meio"><div><b>{t}</b><span>{d}</span></div><a class="btn b-ambar" href="{u}">{b}</a></aside>'
def resumo(t):
    return f'<div class="rapida"><b>Resposta rápida</b><p>{t["resposta"]}</p></div>' if t.get("resposta") else ""
def extras(t):
    q = "".join(f"<details><summary>{a}</summary><p>{b}</p></details>" for a, b in t.get("perguntas", []))
    f = "".join(f'<li id="f-{x["id"]}">{x["ref"]}</li>' for x in sorted(t.get("fontes", []), key=lambda x: re.sub("<.*?>", "", x["ref"]).lower()))
    return vitrine(t) + (f'<h2>Perguntas frequentes</h2><div class="faq-lista">{q}</div>' if q else "") + (f'<div class="fontes"><h2>Referências</h2><ul>{f}</ul></div>' if f else "") + QUEM
QUEM = '<div class="quem"><img src="/img/sorriso-560.webp" alt="Isabelly Pugione" width="560" height="782" loading="lazy" decoding="async"><p><b>Isabelly Pugione</b> é estrategista de marketing para escolas de música e professores. Estuda canto há mais de três anos e trabalha com Nathan Rodrigues, músico, engenheiro de produção e professor em escola de música por 7 anos. <a href="/#sobre">Conheça a gente</a>.</p></div>'
trata = lambda c: re.sub(r"\{\{cta:(.*?)\}\}", meio, re.sub(r"\{\{wa:(.*?)\}\}", lambda m: wa(m.group(1)), c))

saida, mapa = {}, []
for t in textos:
    url = "/conteudos/" + t["slug"]
    ld, mig = migalha(url, ("Conteúdos", "/conteudos/"), (t["tema"], None))
    art = {"@type": "BlogPosting", "headline": t["titulo"], "description": t["desc"], "datePublished": t["data"], "dateModified": t.get("atualizado", t["data"]), "inLanguage": "pt-BR", "author": AUTORA, "publisher": AUTORA, "image": [SITE + f"/img/textos/{t['slug']}-capa.jpg", SITE + f"/img/textos/{t['slug']}.webp"], "mainEntityOfPage": SITE + url, "about": t["tema"], "citation": re.findall(r'href="(https?://[^"]+)"', " ".join(x["ref"] for x in t.get("fontes", [])))}
    outros = [x for x in textos if x is not t]
    outros.sort(key=lambda x: x["tema"] != t["tema"])
    miolo = f"""<article>
<header class="cab com-foto"><div class="wrap"><div>{mig}<h1>{esc(t["titulo"])}</h1><p class="lead">{esc(t["resumo"])}</p><p class="dados">Por Isabelly Pugione · {data(t.get("atualizado", t["data"]))} · {t["minutos"]} min de leitura</p></div>{abertura(t)}</div></header>
<div class="wrap corpo">{arte(cita(resumo(t) + trata(t["corpo"]) + extras(t), t), t)}</div>
</article>
{chamada("raio-x" if t.get("cta") == t.get("produto") else t.get("cta", "raio-x"), t["wa"])}
{servicos()}
<section class="leia"><div class="wrap"><h2>Leia também</h2>{cartoes(outros[:3])}</div></section>"""
    saida[f"conteudos/{t['slug']}.html"] = moldura(url, t["title"], t["desc"], "article", [art, ld], miolo, t["wa"], ("calculadora.js",) if "data-calc" in t["corpo"] else (), f"/img/textos/{t['slug']}-capa.jpg")
    mapa.append((url, t.get("atualizado", t["data"])))
for p in paginas:
    url = "/" + p["slug"]
    ld, mig = migalha(url, (p["titulo"], None))
    rx = p.get("tipo") == "raiox"
    g = [ld, {"@type": "WebPage", "name": p["titulo"], "description": p["desc"], "url": SITE + url, "inLanguage": "pt-BR"} if rx else {"@type": "Service", "name": p["servico"], "description": p["desc"], "url": SITE + url, "provider": {"@type": "ProfessionalService", "@id": SITE + "/#servico", "name": "Isabelly Pugione · Marketing para escolas de música", "url": SITE + "/"}, "areaServed": {"@type": "Country", "name": "Brasil"}}]
    botao = "" if rx else f'<a class="btn b-ambar" href="{wa(p["wa"])}" target="_blank" rel="noopener"><svg><use href="#i-wa"/></svg>{esc(p["botao"])}</a>'
    miolo = f"""<header class="cab"><div class="wrap">{mig}<h1>{esc(p["titulo"])}</h1><p class="lead">{esc(p["resumo"])}</p>{botao}</div></header>
<div class="wrap corpo">{trata(p["corpo"])}</div>
{"" if rx else chamada(p.get("cta", "raio-x"), p["wa"])}
<section class="leia"><div class="wrap"><h2>Para ler agora</h2>{cartoes(textos[:3])}</div></section>"""
    saida[p["slug"] + ".html"] = moldura(url, p["title"], p["desc"], "website", g, miolo, p["wa"], ("raio-x.js",) if rx else ())
    mapa.append((url, p.get("atualizado", p["data"])))
url = "/conteudos/"
ld, mig = migalha(url, ("Conteúdos", None))
m = "Oi, Isabelly! Vim pelos conteúdos do site e quero conversar sobre a minha escola."
desc = "Textos práticos para donos de escola de música e professores: atrair alunos, atender no WhatsApp, definir preços e fazer o aluno continuar."
saida["conteudos/index.html"] = moldura(url, "Conteúdos para escolas de música | Isabelly Pugione", desc, "website", [ld], f"""<header class="cab"><div class="wrap">{mig}<h1>Conteúdos para escolas de música</h1><p class="lead">Textos práticos para atrair alunos, atender melhor, cobrar certo e fazer o aluno continuar.</p></div></header>
<section class="leia"><div class="wrap">{cartoes(textos)}</div></section>
{chamada("raio-x", m)}""", m)
mapa.append((url, max(t["data"] for t in textos)))

home = (F / "home/head.part").read_text(encoding="utf-8") + corpo_home
home = trata(home).replace('data-checkout=""', f'data-checkout="{CFG["checkout_kit"]}"')
c = re.sub(r"\n\s*\n", "\n", re.sub(r"/\*.*?\*/", "", css, flags=re.S))
saida["index.html"] = home.replace('<link rel="stylesheet" href="styles.css">', "<style>\n" + c.strip() + "\n</style>")
mapa.insert(0, ("/", max(d for _, d in mapa)))
saida["sitemap.xml"] = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in mapa) + "</urlset>\n"

# confere links internos
arq = lambda u: "index.html" if u in ("", "/") else (u.strip("/") + "/index.html" if u.endswith("/") else u.strip("/") + ".html")
for n, h in saida.items():
    for l in re.findall(r'href="(/[^"#?]*)', h):
        if "." in l.rsplit("/", 1)[-1]: ok = (R / l.strip("/")).exists()
        else: ok = arq(l) in saida or (R / arq(l)).exists()
        if not ok: sys.exit(f"link quebrado em {n}: {l}")

if len(sys.argv) > 2 and sys.argv[1] == "--previa":
    D = pathlib.Path(sys.argv[2]); shutil.rmtree(D, ignore_errors=True)
    shutil.copytree(R, D, ignore=shutil.ignore_patterns(".git", "fonte", "_*", "README.md"))
    for n, h in saida.items():
        if n.endswith(".html"):
            pre = "../" * n.count("/")
            def rel(m):
                a, u = m.group(1), m.group(2)
                cam, _, anc = u.partition("#")
                f = cam.strip("/") if "." in cam.rsplit("/", 1)[-1] else arq(cam)
                return f'{a}="{pre}{f}{"#" + anc if anc else ""}"'
            h = re.sub(r'(href|src)="(/[^"]*)"', rel, h)
            h = re.sub(r'srcset="([^"]*)"', lambda m: 'srcset="' + re.sub(r"(^|, )/", lambda k: k.group(1) + pre, m.group(1)) + '"', h)
            if n == "raio-x.html": h = h.replace('<script src="raio-x.js"', '<script>window.LINKS=(u)=>u.slice(1)+".html"</script><script src="raio-x.js"')
        (D / n).parent.mkdir(parents=True, exist_ok=True); (D / n).write_text(h, encoding="utf-8")
else:
    for n, h in saida.items():
        (R / n).parent.mkdir(parents=True, exist_ok=True); (R / n).write_text(h, encoding="utf-8")
print("ok:", len(saida) - 1, "páginas,", len(textos), "textos")
