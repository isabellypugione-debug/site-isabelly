#!/usr/bin/env python3
"""Confere os textos contra o MANUAL-DE-REDACAO.md. Uso: python3 -I fonte/revisar.py [endereco-do-texto]
ERRO impede a publicação. AVISO pede uma decisão."""
import re, json, sys, html, pathlib
P = pathlib.Path(__file__).resolve().parent / "conteudos"
CLICHES = ["desvende", "potencialize", "alavanc", "eleve ", "no mundo de hoje", "nos dias de hoje", "neste artigo", "jornada", "descubra o segredo", "vale ressaltar", "é importante destacar", "revolucion", "imperdível", "garantido"]
limpa = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>|\{\{.*?\}\}", " ", h))).strip()
n = lambda t: len(re.findall(r"\w+", t))
ruim = 0
for p in sorted(P.glob("*.html")):
    if len(sys.argv) > 1 and p.stem != sys.argv[1]: continue
    cab, corpo = p.read_text(encoding="utf-8").split("\n---\n", 1)
    d = json.loads(cab); E, A = [], []
    k = d.get("palavra", "").lower(); resp = limpa(d.get("resposta", "")); perg = d.get("perguntas", []); fontes = d.get("fontes", [])
    if not k: E.append("falta 'palavra' (palavra-chave)")
    if not 30 <= n(resp) <= 75: E.append(f"resposta rápida com {n(resp)} palavras (30 a 75)")
    if not 45 <= len(d["title"]) <= 65: E.append(f"title com {len(d['title'])} caracteres (45 a 65)")
    if not 130 <= len(d["desc"]) <= 160: E.append(f"desc com {len(d['desc'])} caracteres (130 a 160)")
    if k and k not in d["title"].lower() and k not in d["titulo"].lower(): E.append("palavra-chave fora do título")
    if not 3 <= len(perg) <= 5: E.append(f"{len(perg)} perguntas frequentes (3 a 5)")
    if len(fontes) < 2: E.append(f"{len(fontes)} fontes (mínimo 2)")
    for f in fontes:
        if "Acesso em:" not in f or "href=" not in f: E.append("fonte sem link ou sem 'Acesso em'")
    links = re.findall(r'href="([^"]+)"', corpo); inter = {l for l in links if l.startswith("/")}
    if not any(l.startswith("http") for l in links): E.append("nenhum link externo no corpo")
    cta = re.findall(r"\{\{cta:(.*?)\}\}", corpo)
    if not cta: E.append("falta o convite no meio: {{cta:...}}")
    if len(inter) + len(set(cta)) < 3: E.append("menos de 3 links internos")
    if not any(l.startswith("/conteudos/") for l in inter): E.append("nenhum link para outro texto")
    if len(re.findall("<h2", corpo)) < 4: E.append("menos de 4 subtítulos")
    for s in re.split(r"<h[23][^>]*>", corpo):
        if n(limpa(s)) > 300: E.append(f"trecho com {n(limpa(s))} palavras sem subtítulo: {limpa(s)[:40]}...")
    tudo = " ".join([limpa(corpo), resp, *(limpa(a + " " + b) for a, b in perg)])
    if re.search(r"[—–]", tudo): E.append("tem travessão")
    if re.search("[\U0001F300-\U0001FAFF\u2600-\u27BF]", tudo): E.append("tem emoji")
    for c in CLICHES:
        if c in tudo.lower(): A.append(f"clichê: {c.strip()}")
    paras = [limpa(x) for x in re.findall(r"<(?:p|li)[^>]*>(.*?)</(?:p|li)>", corpo, re.S)]
    frases = [f for x in paras for f in re.split(r"(?<=[.!?])\s+", x) if f]
    longas = [f for f in frases if n(f) > 25]
    for f in longas: A.append(f"frase com {n(f)} palavras: {f[:60]}...")
    for x in paras:
        if n(x) > 70: A.append(f"parágrafo com {n(x)} palavras: {x[:40]}...")
    print(f"\n{p.stem}: {n(limpa(corpo))} palavras, média de {sum(map(n, frases))/max(1,len(frases)):.0f} por frase")
    for e in E: print("  ERRO ", e)
    for a in A: print("  AVISO", a)
    ruim += len(E)
print("\n" + ("Tudo certo." if not ruim else f"{ruim} erro(s) para corrigir.")); sys.exit(bool(ruim))
