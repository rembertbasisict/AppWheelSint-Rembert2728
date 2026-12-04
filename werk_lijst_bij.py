#!/usr/bin/env python3
"""Werk het AppWheel bij vanuit de lijst met RembertPRO-URL's.

De lijst is de basis: elke tool met een URL is actief. Een tool op het wiel
zonder URL, of een URL zonder tool op het wiel, gaat naar het archief.

Gebruik:
  python3 scripts/werk_lijst_bij.py lijst.txt --jaar 2728            # aanvullen
  python3 scripts/werk_lijst_bij.py lijst.txt --jaar 2728 --volledig # lijst vervangt alles
  python3 scripts/werk_lijst_bij.py lijst.txt --jaar 2728 --proef    # alleen rapport

Toegelaten regels in lijst.txt (één tool per regel):
  https://.../Bronmateriaal/Padlet          (naam = laatste deel van de URL)
  Padlet: https://...                       (ook met "* " ervoor)
  [Padlet](https://...)
Extra opties:
  --reden "Licentie stopgezet"   reden voor apps die nu naar het archief gaan
  --wiel BaO                     koppel de links in deze lijst enkel aan het BaO-wiel
"""
import argparse, json, re, sys, urllib.parse
from pathlib import Path

ALIAS = {  # mapnaam op RembertPRO -> naam op het wiel
    "claudeai": "Claude", "bingchat": "Bing Chat", "microbit": "micro:bit",
    "minecraftforeducation": "Minecraft Education", "gemininotebook": "NotebookLM",
    "smartsymbols": "Smart Symbols", "copilot": "Copilot", "capcut": "CapCut",
}

def norm(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())

def block(html, name):
    m = re.search(rf"/\*{name}-START\*/\nconst {name}=(.*?);\n/\*{name}-END\*/", html, re.S)
    if not m:
        sys.exit(f"Blok {name} niet gevonden in index.html")
    return m, json.loads(m.group(1))

def put(html, m, name, value):
    txt = json.dumps(value, ensure_ascii=False, indent=0 if name == "TOOLS" else 1)
    return html[:m.start()] + f"/*{name}-START*/\nconst {name}={txt};\n/*{name}-END*/" + html[m.end():]

def parse(path):
    out = []
    for raw in Path(path).read_text(encoding="utf-8").splitlines():
        line = raw.strip().lstrip("*-• ").strip()
        if not line or "http" not in line:
            continue
        m = re.match(r"\[(.+?)\]\((https?://\S+?)\)", line)
        if m:
            out.append((m.group(1).strip(), m.group(2))); continue
        m = re.match(r"(.+?)\s*[:–-]\s*(https?://\S+)", line)
        if m and not m.group(1).startswith("http"):
            out.append((m.group(1).strip(), m.group(2))); continue
        m = re.search(r"https?://\S+", line)
        url = m.group(0)
        naam = urllib.parse.unquote(url.split("?")[0].rstrip("/").rsplit("/", 1)[-1])
        out.append((naam, url))
    return out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("lijst")
    ap.add_argument("--jaar", required=True, help="schooljaar, bv. 2728")
    ap.add_argument("--html", default=str(Path(__file__).resolve().parent.parent / "index.html"))
    ap.add_argument("--volledig", action="store_true", help="de lijst vervangt alle links")
    ap.add_argument("--reden", default="")
    ap.add_argument("--wiel", choices=["SO", "BaO"])
    ap.add_argument("--proef", action="store_true", help="niets wegschrijven")
    a = ap.parse_args()

    html = Path(a.html).read_text(encoding="utf-8")
    spots = json.loads(re.search(r"const SPOTS=(\{.*?\});\n", html, re.S).group(1))
    wiel = {s[0] for k in spots for s in spots[k]}
    bynorm = {norm(n): n for n in wiel}
    mt, tools = block(html, "TOOLS")
    ma, archief = block(html, "ARCHIEF")
    oud = dict(tools)

    nieuw = {}
    for naam, url in parse(a.lijst):
        n = ALIAS.get(norm(naam)) or bynorm.get(norm(naam)) or naam
        nieuw[f"{n}|{a.wiel}" if a.wiel else n] = url

    if a.volledig:
        tools = nieuw
    else:
        tools.update(nieuw)

    basis = lambda k: k.split("|")[0]
    actief = {basis(k) for k in tools}
    arch = {x["n"]: x for x in archief}
    rapport = {"toegevoegd": [], "gewijzigd": [], "weggevallen": [], "terug_uit_archief": [],
               "naar_archief": [], "niet_op_wiel": []}
    for k, u in nieuw.items():
        if k not in oud: rapport["toegevoegd"].append(k)
        elif oud[k] != u: rapport["gewijzigd"].append(k)
    for k in oud:
        if k not in tools: rapport["weggevallen"].append(k)

    for n in list(arch):  # opnieuw actief en op het wiel -> uit het archief
        if n in actief and n in wiel:
            rapport["terug_uit_archief"].append(n); del arch[n]
    for n in sorted(wiel - actief):  # op het wiel, geen link meer
        if n not in arch:
            arch[n] = {"n": n, "jaar": a.jaar, "reden": a.reden or "Niet meer in de lijst van RembertPRO",
                       "url": oud.get(n, "")}
            rapport["naar_archief"].append(n)
    for n in sorted(actief - wiel):  # link, maar op geen enkel wiel
        rapport["niet_op_wiel"].append(n)
        if n not in arch:
            arch[n] = {"n": n, "jaar": a.jaar, "reden": a.reden or "Staat niet (meer) op het wiel",
                       "url": tools.get(n, "")}
            rapport["naar_archief"].append(n)
        else:
            arch[n]["url"] = tools.get(n, arch[n].get("url", ""))

    print(f"Lijst: {len(nieuw)} links ingelezen, {len(tools)} actief, {len(wiel)} tools op de wielen, {len(arch)} in het archief.")
    for k, v in rapport.items():
        if v:
            print(f"- {k.replace('_', ' ')} ({len(v)}): " + ", ".join(sorted(set(v), key=str.lower)))
    if a.proef:
        print("Proef: niets weggeschreven."); return
    html = put(html, mt, "TOOLS", dict(sorted(tools.items(), key=lambda x: x[0].lower())))
    _, _ = block(html, "ARCHIEF")
    ma, _ = block(html, "ARCHIEF")
    html = put(html, ma, "ARCHIEF", sorted(arch.values(), key=lambda x: x["n"].lower()))
    Path(a.html).write_text(html, encoding="utf-8")
    print(f"Bijgewerkt: {a.html}")

if __name__ == "__main__":
    main()
