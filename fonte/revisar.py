#!/usr/bin/env python3
"""Confere os textos contra o MANUAL-DE-REDACAO.md. Uso: python3 -I fonte/revisar.py [endereco-do-texto]
ERRO impede a publicação. AVISO pede uma decisão."""
import re, json, sys, html, pathlib
P = pathlib.Path(__file__).resolve().parent / "conteudos"
CLICHES = ["desvende", "potencialize", "alavanc", "eleve ", "no mundo de hoje", "nos dias de hoje", "neste artigo", "jornada", "descubra o segredo", "vale ressaltar", "é importante destacar", "revolucion", "imperdível", "garantido"]
limpa = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>|\{\{.*?\}\}", "", re.sub(r"</(p|li|h\d|tr|td|th|div)>", " ", h)))).strip()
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
    usadas = set(re.findall(r"\{\{f:(.*?)\}\}", corpo + d.get("resposta", "") + json.dumps(perg, ensure_ascii=False))); ids = {f["id"] for f in fontes}
    for i in usadas - ids: E.append(f"citação sem referência: {i}")
    for i in ids - usadas: E.append(f"referência que não é citada no texto: {i}")
    for f in fontes:
        ref = f["ref"]
        if not re.search(r"Disponível em: <a href=.*?</a>\. Acesso em: \d{1,2} \w+\.? \d{4}\.$", ref): E.append(f"referência fora do padrão (Disponível em / Acesso em): {f['id']}")
        if "<b>" not in ref: E.append(f"referência sem título em destaque: {f['id']}")
        if not re.search(r", (\d{4}|\[\d{4}\?\])[a-z]?$", f["cita"]): E.append(f"citação sem ano: {f['cita']}")
        nome = re.split(r"[,;]", f["cita"])[0]
        if nome.isupper() and len(nome) > 6: E.append(f"autor em maiúsculas dentro dos parênteses (NBR 10520:2023): {f['cita']}")
        if not limpa(ref).upper().startswith(nome.upper()): E.append(f"autor da citação não bate com a referência: {f['cita']}")
    R = P.parent.parent / "img/textos"
    if not d.get("foto") or not (R / f"{p.stem}.webp").exists(): E.append("falta a foto de abertura")
    if not (R / f"{p.stem}-capa.jpg").exists(): E.append("falta a capa de compartilhamento (rode fonte/imagens.js)")
    artes = re.findall(r"\{\{arte:(\d)\|(.*?)\|(.*?)\}\}", corpo)
    if not artes: E.append("falta pelo menos 1 infográfico: {{arte:1|descrição|legenda}}")
    for a, alt, leg in artes:
        if not (R / f"{p.stem}-{a}.webp").exists(): E.append(f"imagem {a} não existe")
        if len(alt) < 40: E.append(f"descrição da imagem {a} muito curta")
        if "Fonte:" not in leg: E.append(f"legenda da imagem {a} sem fonte")
    if d.get("produto") not in ("kit", "mentoria") or not d.get("venda"): E.append("falta o produto em destaque: 'produto' e 'venda'")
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
