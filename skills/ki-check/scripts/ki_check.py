#!/usr/bin/env python3
"""Stilprüfung auf typische KI-Merkmale (Deutsch und Englisch).

Kein echter KI-Detektor: misst Merkmale, auf die Detektoren und menschliche Leser
anspringen (gleichförmige Sätze, Modewörter, Gedankenstriche, Dreierlisten ...).
Nur Python-Standardbibliothek, läuft offline.

Aufruf:  python3 ki_check.py datei.txt      oder   echo "Text" | python3 ki_check.py -
Option:  --json   gibt das Ergebnis als JSON aus
"""
import json
import re
import statistics
import sys
from collections import Counter

AI_WORDS = [
    # Deutsch
    "darüber hinaus", "zudem", "des weiteren", "maßgeblich", "entscheidend",
    "vielfältig", "nahtlos", "ganzheitlich", "landschaft", "eintauchen", "tauchen wir",
    "fungiert als", "unterstreicht", "unterstreichen", "bemerkenswert", "essenziell",
    "von zentraler bedeutung", "spielt eine zentrale rolle", "spielt eine entscheidende rolle",
    "es ist wichtig zu beachten", "es ist wichtig zu betonen", "in der heutigen",
    "in einer welt", "zusammenfassend lässt sich", "insgesamt lässt sich", "abschließend lässt sich",
    "nicht zuletzt", "facettenreich", "umfassend", "innovativ", "revolutionär",
    "bahnbrechend", "eindrucksvoll", "beeindruckend", "wegweisend",
    "ein wichtiger schritt", "schlüsselrolle", "im folgenden", "lassen sie uns",
    "nachhaltig prägen", "gewinnt zunehmend an bedeutung", "zunehmend an bedeutung", "immer mehr an bedeutung",
    "dynamisch", "synergie", "potenzial entfalten", "spannungsfeld", "fazit:",
    "kurz gesagt", "letztendlich", "auf den punkt gebracht", "mehr als nur",
    # Englisch
    "delve", "crucial", "pivotal", "tapestry", "landscape", "seamless", "robust",
    "leverage", "foster", "underscore", "intricate", "notably", "moreover",
    "furthermore", "in conclusion", "it's important to note", "it is important to note",
    "navigate", "realm", "testament", "vibrant", "showcase", "multifaceted",
    "comprehensive", "in today's", "ever-evolving", "game-changer", "unlock",
    "elevate", "embark", "meticulous", "commendable", "additionally",
]

SENT_SPLIT = re.compile(r"(?<=[.!?…])\s+(?=[\"„»(A-ZÄÖÜ0-9])")
def word_re(w):
    # Einzelwörter auch gebeugt finden (entscheidend -> entscheidende), Phrasen exakt
    tail = r"[a-zäöüß]{0,3}" if " " not in w and w[-1].isalpha() else ""
    return re.compile(r"(?<![a-zäöüß])" + re.escape(w) + tail + r"(?![a-zäöüß])")


AI_RES = [(w, word_re(w)) for w in AI_WORDS]


WORD = re.compile(r"[A-Za-zÄÖÜäöüß][A-Za-zÄÖÜäöüß'-]*")


def sentences(text):
    flat = re.sub(r"\s*\n\s*", " \n ", text.strip())
    parts = []
    for block in flat.split(" \n "):
        block = block.strip()
        if not block:
            continue
        parts.extend(s.strip() for s in SENT_SPLIT.split(block) if s.strip())
    return parts


def words(s):
    return WORD.findall(s)


def mattr(tokens, window=50):
    toks = [t.lower() for t in tokens]
    if len(toks) < window:
        return len(set(toks)) / max(len(toks), 1)
    vals = [len(set(toks[i:i + window])) / window for i in range(len(toks) - window + 1)]
    return sum(vals) / len(vals)


def clamp(x):
    return max(0.0, min(1.0, x))


def analyse(text):
    sents = sentences(text)
    toks = words(text)
    n = max(len(toks), 1)
    per_k = 1000 / n
    lens = [len(words(s)) for s in sents if words(s)]
    low = text.lower()
    paragraphs = [p for p in re.split(r"\n\s*\n", text) if p.strip()]

    checks = {}

    # 1 Satzlängen-Variation (burstiness)
    if len(lens) >= 4:
        cv = statistics.pstdev(lens) / statistics.mean(lens)
        checks["satzlaengen_variation"] = {
            "wert": round(cv, 2),
            "risiko": clamp((0.55 - cv) / 0.30),
            "hinweis": "Satzlängen zu gleichmäßig. Kurze Sätze und auch mal einen langen einbauen."
            if cv < 0.45 else "ok",
        }
        band = sum(1 for l in lens if 12 <= l <= 25) / len(lens)
        checks["mittellange_saetze"] = {
            "wert": round(band, 2),
            "risiko": clamp((band - 0.5) / 0.4),
            "hinweis": "Fast alle Sätze 12–25 Wörter lang." if band > 0.7 else "ok",
        }

    # 2 Modewörter
    hits = []
    for w, rx in AI_RES:
        hits.extend(w for _ in rx.finditer(low))
    rate = len(hits) * per_k
    checks["modewoerter"] = {
        "wert": round(rate, 1),
        "treffer": dict(Counter(hits).most_common()),
        "risiko": clamp(rate / 12),
        "hinweis": "Typische KI-Wörter ersetzen oder streichen." if hits else "ok",
    }

    # 3 Gedankenstriche
    dashes = len(re.findall(r"\s[–—]\s|—", text))
    checks["gedankenstriche"] = {
        "wert": dashes,
        "risiko": clamp(dashes * per_k / 8),
        "hinweis": "Gedankenstriche durch Punkt, Komma oder Klammer ersetzen." if dashes > 1 else "ok",
    }

    # 4 Dreierlisten
    triads = len(re.findall(r"\b\w+, \w+(?: \w+)? (?:und|oder|and|or) \w+", text))
    checks["dreierlisten"] = {
        "wert": triads,
        "risiko": clamp(triads * per_k / 10),
        "hinweis": "Viele Aufzählungen mit genau drei Gliedern." if triads * per_k > 5 else "ok",
    }

    # 5 Kontrastfloskeln
    contrast = len(re.findall(
        r"nicht (?:nur|bloß|einfach|um)\b[^.!?]{0,60}\b(?:sondern|es geht um)|"
        r"not (?:just|only|merely)\b[^.!?]{0,60}\bbut|it'?s not\b[^.!?]{0,40}\bit'?s", low))
    checks["kontrastfloskeln"] = {
        "wert": contrast,
        "risiko": clamp(contrast * per_k / 4),
        "hinweis": "„Nicht nur … sondern“ / „not X but Y“ zu oft." if contrast > 1 else "ok",
    }

    # 6 Satzanfänge
    starts = [words(s)[0].lower() for s in sents if words(s)]
    if len(starts) >= 5:
        top, cnt = Counter(starts).most_common(1)[0]
        share = cnt / len(starts)
        checks["satzanfaenge"] = {
            "wert": f"{top} ({cnt}x)",
            "risiko": clamp((share - 0.15) / 0.25),
            "hinweis": f"Viele Sätze beginnen mit „{top}“." if share > 0.25 else "ok",
        }

    # 7 Absätze gleich lang
    if len(paragraphs) >= 3:
        plens = [len(words(p)) for p in paragraphs]
        pcv = statistics.pstdev(plens) / max(statistics.mean(plens), 1)
        checks["absatzlaengen"] = {
            "wert": round(pcv, 2),
            "risiko": clamp((0.35 - pcv) / 0.25),
            "hinweis": "Absätze fast gleich lang." if pcv < 0.2 else "ok",
        }

    # 8 Wortvielfalt
    if n >= 80:
        m = mattr(toks)
        checks["wortvielfalt"] = {
            "wert": round(m, 2),
            "risiko": clamp((0.72 - m) / 0.12),
            "hinweis": "Wenig Wortvielfalt, Wiederholungen." if m < 0.66 else "ok",
        }

    # 9 Formatierung in Fließtext
    fmt = len(re.findall(r"\*\*[^*]+\*\*|^#+ |^\s*[-*•] ", text, re.M))
    checks["formatierung"] = {
        "wert": fmt,
        "risiko": clamp(fmt * per_k / 15),
        "hinweis": "Fettdruck, Überschriften oder Stichpunkte in einem Fließtext." if fmt > 2 else "ok",
    }

    # 9b Doppelpunkt-Überleitungen („Der Haken:“, „Das Problem:“, „The catch:“)
    labels = len(re.findall(r"(?:^|[.!?]\s+)(?:der|die|das|the|mein|my)?\s?[A-ZÄÖÜa-zäöü]+(?: [a-zäöü]+)?:\s+[A-ZÄÖÜ]", text))
    checks["doppelpunkt_ueberleitung"] = {
        "wert": labels,
        "risiko": clamp(labels * per_k / 8),
        "hinweis": "Überleitungen wie „Der Haken:“ oder „Das Problem:“ ausschreiben." if labels else "ok",
    }

    # 10 Floskel-Einstieg / -Schluss
    first = sents[0].lower() if sents else ""
    last = sents[-1].lower() if sents else ""
    opener = bool(re.match(r"(in der heutigen|in einer welt|in today's|in a world|stellen sie sich vor|imagine)", first))
    closer = bool(re.match(r"(zusammenfassend|insgesamt|abschließend|letztendlich|fazit|in conclusion|ultimately|overall)", last))
    checks["einstieg_schluss"] = {
        "wert": {"floskel_einstieg": opener, "floskel_schluss": closer},
        "risiko": 0.5 * opener + 0.5 * closer,
        "hinweis": "Floskel am Anfang oder Ende." if opener or closer else "ok",
    }

    weights = {
        "satzlaengen_variation": 3, "mittellange_saetze": 1.5, "modewoerter": 3,
        "gedankenstriche": 1.5, "dreierlisten": 1, "kontrastfloskeln": 1.5,
        "satzanfaenge": 1, "absatzlaengen": 1, "wortvielfalt": 1,
        "formatierung": 1, "einstieg_schluss": 1, "doppelpunkt_ueberleitung": 1,
    }
    tot = sum(weights[k] for k in checks)
    score = round(100 * sum(checks[k]["risiko"] * weights[k] for k in checks) / tot)

    flagged = []
    for s in sents:
        sl = s.lower()
        why = [w for w, rx in AI_RES if rx.search(sl)]
        if re.search(r"\s[–—]\s|—", s):
            why.append("Gedankenstrich")
        if re.search(r"nicht (?:nur|bloß)\b.*\bsondern|not (?:just|only)\b.*\bbut", sl):
            why.append("Kontrastfloskel")
        if why:
            flagged.append({"satz": s, "gruende": why})

    for c in checks.values():
        c["risiko"] = round(c["risiko"], 2)

    return {
        "stil_score": score,
        "einstufung": "unauffällig" if score < 25 else "grenzwertig" if score < 45 else "auffällig",
        "woerter": len(toks),
        "saetze": len(sents),
        "pruefungen": checks,
        "markierte_saetze": flagged,
        "hinweis": "Heuristik, kein Beweis. Unter 25 = unauffällig. Bei weniger als 150 Wörtern wenig aussagekräftig."
        if len(toks) >= 150 else "Text unter 150 Wörtern: Ergebnis kaum aussagekräftig.",
    }


def main():
    args = [a for a in sys.argv[1:] if a != "--json"]
    src = args[0] if args else "-"
    text = sys.stdin.read() if src == "-" else open(src, encoding="utf-8").read()
    r = analyse(text)
    if "--json" in sys.argv:
        print(json.dumps(r, ensure_ascii=False, indent=2))
        return
    print(f"Stil-Score: {r['stil_score']}/100 ({r['einstufung']}), {r['woerter']} Wörter, {r['saetze']} Sätze")
    for k, c in r["pruefungen"].items():
        if c["hinweis"] != "ok":
            print(f"  ! {k}: {c['wert']} – {c['hinweis']}")
    if r["markierte_saetze"]:
        print("Markierte Sätze:")
        for f in r["markierte_saetze"]:
            print(f"  - {f['satz'][:120]}  [{', '.join(f['gruende'])}]")
    print(r["hinweis"])


if __name__ == "__main__":
    main()
