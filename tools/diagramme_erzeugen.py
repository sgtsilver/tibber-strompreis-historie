#!/usr/bin/env python3
"""Erzeugt die statischen Diagramme (SVG) und die README.md aus den CSV-Dateien in data/.

Nur Python-Standardbibliothek. Aufruf:  python3 tools/diagramme_erzeugen.py
"""
import csv
import math
import sys
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
OUT = ROOT / "diagramme"
OUT.mkdir(exist_ok=True)

MON = ["Jan", "Feb", "Mär", "Apr", "Mai", "Jun", "Jul", "Aug", "Sep", "Okt", "Nov", "Dez"]
MONL = ["Januar", "Februar", "März", "April", "Mai", "Juni", "Juli", "August", "September", "Oktober", "November", "Dezember"]

INK, INK2, GRID, AXIS, SERIES, SURFACE = "#191919", "#5f6368", "#e7e7e7", "#b9bcc1", "#257de0", "#ffffff"
PART_COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac", "#008a17"]
PARTS = [("energie", "Energie (Börsenpreis und Beschaffungskosten)"), ("netzentgelt", "Netzentgelt Hamburg"),
         ("konzessionsabgabe", "Konzessionsabgabe"), ("umlagen", "Umlagen"), ("stromsteuer", "Stromsteuer"),
         ("mehrwertsteuer", "Mehrwertsteuer 19 %")]
FONT = "system-ui, -apple-system, 'Segoe UI', Roboto, Helvetica, Arial, sans-serif"
OVER_TOP = 1.5


def de(v, d=3):
    return ("−" if v < 0 else "") + f"{abs(v):.{d}f}".replace(".", ",")


def thou(n):
    return f"{n:,}".replace(",", ".")


def day_short(iso):
    return f"{int(iso[8:10])}. {MON[int(iso[5:7]) - 1]}"


def day_full(iso):
    return f"{day_short(iso)} {iso[:4]}"


def month_long(ym):
    return f"{MONL[int(ym[5:7]) - 1]} {ym[:4]}"


def nice_ticks(lo, hi, count):
    import math
    raw = (hi - lo) / count
    p = 10 ** math.floor(math.log10(raw))
    f = raw / p
    step = (1 if f < 1.5 else 2 if f < 3.5 else 5 if f < 7.5 else 10) * p
    out, v = [], math.ceil(lo / step - 1e-9) * step
    while v <= hi + 1e-9:
        out.append(round(v, 6))
        v += step
    return out


# ---------- data ----------
def read(name):
    with open(ROOT / "data" / name, newline="") as f:
        return list(csv.DictReader(f))


months = []
for r in read("monatlich.csv"):
    months.append({
        "ym": r["monat"], "min": float(r["niedrigster"]), "med": float(r["median"]), "max": float(r["hoechster"]),
        "mean": float(r["durchschnitt"]),
        "parts": {k: float(r["durchschnitt_davon_" + (k + "_netto" if k == "energie" else k)]) for k, _ in PARTS},
        "hours": int(r["stunden"]), "days_data": int(r["tage_mit_daten"]), "days_period": int(r["tage_im_zeitraum"]),
        "days_cal": int(r["tage_im_monat"]), "min_t": r["niedrigster_zeitpunkt"], "max_t": r["hoechster_zeitpunkt"],
        "trend": float(r["trend_letzte_vs_erste_woche_prozent"]) if r["trend_letzte_vs_erste_woche_prozent"] else None,
        "cheap_day": r["guenstigster_tag"], "cheap_val": float(r["guenstigster_tag_median"]),
        "dear_day": r["teuerster_tag"], "dear_val": float(r["teuerster_tag_median"]),
    })
days = [{"d": r["datum"], "med": float(r["median"]), "min": float(r["niedrigster"]), "max": float(r["hoechster"])} for r in read("taeglich.csv")]
g = read("gesamt.csv")[0]
rates = read("preisbestandteile.csv")
first_iso, last_iso = g["erster_zeitpunkt"], g["letzter_zeitpunkt"]
days_by_month = {}
for d in days:
    days_by_month.setdefault(d["d"][:7], {})[int(d["d"][8:10])] = d


# ---------- svg helpers ----------
class Svg:
    def __init__(self, w, h, title, desc):
        self.w, self.h, self.parts = w, h, []
        self.head = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
                     f'role="img" aria-labelledby="t d" font-family="{FONT}">\n<title id="t">{escape(title)}</title>\n<desc id="d">{escape(desc)}</desc>\n'
                     f'<rect width="{w}" height="{h}" rx="10" fill="{SURFACE}" stroke="#e1e3e6"/>')

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=11, fill=INK2, anchor="start", weight="400"):
        self.add(f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" fill="{fill}" text-anchor="{anchor}" font-weight="{weight}">{escape(s)}</text>')

    def done(self):
        return self.head + "\n" + "\n".join(self.parts) + "\n</svg>\n"


def plot(svg, pts, x_l, x_r, y_t, y_b, y0, y1, yticks, xticks, uid, labels=(), hollow=()):
    """Band (min-max) + median line. pts: list of dict|None. Returns X, Y scale functions."""
    n = len(pts)
    pw, ph = x_r - x_l, y_b - y_t
    X = lambda i: x_l + (pw / 2 if n == 1 else i * pw / (n - 1))
    Y = lambda v: y_t + (y1 - v) / (y1 - y0) * ph
    for v in yticks:
        y = Y(v)
        is_zero = v == 0 and y0 < 0
        svg.add(f'<line x1="{x_l}" x2="{x_r}" y1="{y:.1f}" y2="{y:.1f}" stroke="{AXIS if is_zero else GRID}" stroke-width="1"/>')
        svg.text(x_l - 6, y + 3.5, de(v, 2), anchor="end")
    for (i, label, anchor) in xticks:
        svg.text(X(i), y_b + 15, label, anchor=anchor)
    svg.add(f'<clipPath id="{uid}"><rect x="{x_l - 1}" y="{y_t}" width="{pw + 2}" height="{ph}"/></clipPath>')
    svg.add(f'<g clip-path="url(#{uid})">')
    runs, run = [], []
    for i, p in enumerate(pts):
        if p:
            run.append(i)
        elif run:
            runs.append(run)
            run = []
    if run:
        runs.append(run)
    for r in runs:
        if len(r) == 1:
            i, p = r[0], pts[r[0]]
            svg.add(f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{Y(p["max"]):.1f}" y2="{Y(p["min"]):.1f}" stroke="{SERIES}" stroke-width="3" stroke-linecap="round" opacity="0.18"/>')
            svg.add(f'<line x1="{X(i) - 3:.1f}" x2="{X(i) + 3:.1f}" y1="{Y(p["med"]):.1f}" y2="{Y(p["med"]):.1f}" stroke="{SERIES}" stroke-width="2" stroke-linecap="round"/>')
            continue
        up = [f"{X(i):.1f},{Y(pts[i]['max']):.1f}" for i in r]
        dn = [f"{X(i):.1f},{Y(pts[i]['min']):.1f}" for i in reversed(r)]
        svg.add(f'<polygon points="{" ".join(up + dn)}" fill="{SERIES}" opacity="0.16"/>')
        line = " ".join("%.1f,%.1f" % (X(i), Y(pts[i]["med"])) for i in r)
        svg.add(f'<polyline points="{line}" fill="none" stroke="{SERIES}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
    svg.add("</g>")
    for i in hollow:
        if pts[i]:
            svg.add(f'<circle cx="{X(i):.1f}" cy="{Y(pts[i]["med"]):.1f}" r="4" fill="{SURFACE}" stroke="{SERIES}" stroke-width="2"/>')
    for i, p in enumerate(pts):
        if p and p["max"] > y1:
            x, y = X(i), y_t + 1
            svg.add(f'<polygon points="{x - 5:.1f},{y + 8:.1f} {x + 5:.1f},{y + 8:.1f} {x:.1f},{y:.1f}" fill="{SERIES}"/>')
    for (i, v, text, dx, dy, dot, absy) in labels:
        if dot:
            svg.add(f'<circle cx="{X(i):.1f}" cy="{Y(v):.1f}" r="4" fill="{SERIES}" stroke="{SURFACE}" stroke-width="2"/>')
        svg.text(X(i) + dx, (absy if absy is not None else Y(v)) + dy, text, size=11, fill=INK, weight="600")
    return X, Y


# ---------- overview ----------
def overview():
    W, H = 1000, 460
    svg = Svg(W, H, "Niedrigster Preis, Median und höchster Preis je Monat",
              f"Monatliche Stundenpreise in Euro pro kWh von {month_long(months[0]['ym'])} bis {month_long(months[-1]['ym'])}.")
    svg.text(24, 32, "Niedrigster Preis, Median und höchster Preis je Monat", size=17, fill=INK, weight="650")
    svg.text(24, 52, "in €/kWh; Linie = Median des Monats, Band = günstigste bis teuerste Stunde", size=12)
    # legend
    x = 24
    y = 78
    svg.add(f'<line x1="{x}" x2="{x + 18}" y1="{y - 4}" y2="{y - 4}" stroke="{SERIES}" stroke-width="2" stroke-linecap="round"/>')
    svg.text(x + 24, y, "Median des Monats", size=12); x += 24 + 7 * 17 + 22
    svg.add(f'<rect x="{x}" y="{y - 10}" width="18" height="10" rx="2" fill="{SERIES}" opacity="0.16"/>')
    svg.text(x + 24, y, "Günstigste bis teuerste Stunde", size=12); x += 24 + 6.5 * 30 + 22
    svg.add(f'<circle cx="{x + 5}" cy="{y - 4}" r="4" fill="{SURFACE}" stroke="{SERIES}" stroke-width="2"/>')
    svg.text(x + 18, y, "weniger als 80 % der Tage mit Daten", size=12); x += 18 + 6.2 * 36 + 22
    svg.add(f'<polygon points="{x},{y} {x + 10},{y} {x + 5},{y - 8}" fill="{SERIES}"/>')
    svg.text(x + 16, y, "Wert oberhalb des Diagramms", size=12)

    xt = []
    for i, m in enumerate(months):
        mm = int(m["ym"][5:7])
        if mm == 1:
            xt.append((i, m["ym"][:4], "middle"))
        elif mm == 7:
            xt.append((i, "Jul", "middle"))
    pts = [{"med": m["med"], "min": m["min"], "max": m["max"]} for m in months]
    hollow = [i for i, m in enumerate(months) if m["days_data"] / m["days_cal"] < 0.8]
    low_i = min(range(len(months)), key=lambda i: months[i]["min"])
    last = len(months) - 1
    labels = [(last, months[last]["med"], de(months[last]["med"]), 9, 4, last not in hollow, None),
              (low_i, months[low_i]["min"], f"{de(months[low_i]['min'])} am {day_full(months[low_i]['min_t'][:10])}", 8, 4, True, None)]
    for i, m in enumerate(months):
        if m["max"] > OVER_TOP:
            labels.append((i, m["max"], f"{de(m['max'])} am {day_full(m['max_t'][:10])}", 10, 0, False, 118 + 9))
    plot(svg, pts, 60, W - 70, 118, H - 40, -0.5, OVER_TOP, [-0.5, 0, 0.5, 1, 1.5], xt, "cu", labels, hollow)
    (OUT / "uebersicht.svg").write_text(svg.done(), encoding="utf-8")


# ---------- composition of the monthly average ----------
def mix_chart():
    W, H = 1000, 470
    svg = Svg(W, H, "Was im Preis steckt: Zusammensetzung des Monatsdurchschnitts",
              "Monatsdurchschnitt in Euro pro kWh, aufgeteilt in Energie, Netzentgelt, Konzessionsabgabe, Umlagen, Stromsteuer und Mehrwertsteuer.")
    svg.text(24, 32, "Was im Preis steckt: Zusammensetzung des Monatsdurchschnitts", size=17, fill=INK, weight="650")
    svg.text(24, 52, "in €/kWh; Netzentgelt, Konzessionsabgabe, Umlagen und Stromsteuer netto, Mehrwertsteuer auf alles", size=12)
    x, y = 24, 78
    for i, (_, label) in enumerate(PARTS):
        if i == 3:
            x, y = 24, 98
        svg.add(f'<rect x="{x}" y="{y - 10}" width="12" height="12" rx="3" fill="{PART_COLORS[i]}"/>')
        svg.text(x + 18, y, label, size=12)
        x += 18 + 6.4 * len(label) + 26
    l, r, t, b = 52, W - 20, 120, H - 34
    n = len(months)
    slot = (r - l) / n
    bw = min(24, slot * 0.62)
    top = math.ceil(max(m["mean"] for m in months) * 10 + 1e-6) / 10
    Y = lambda v: t + (top - v) / top * (b - t)
    v = 0.0
    while v <= top + 1e-9:
        svg.add(f'<line x1="{l}" x2="{r}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="{AXIS if v == 0 else GRID}" stroke-width="1"/>')
        svg.text(l - 6, Y(v) + 3.5, de(v, 2), anchor="end")
        v = round(v + 0.1, 1)
    for i, m in enumerate(months):
        cx = l + slot * i + slot / 2
        mm = int(m["ym"][5:7])
        if mm in (1, 7):
            svg.text(cx, b + 15, m["ym"][:4] if mm == 1 else "Jul", anchor="middle")
        x0, base = cx - bw / 2, 0.0
        for k, (key, _) in enumerate(PARTS):
            val = m["parts"][key]
            yb, yt = Y(base), Y(base + val)
            hgt = max(0.0, yb - yt - (2 if k else 0))
            if k == len(PARTS) - 1:
                rr = min(4, bw / 2, hgt)
                svg.add(f'<path d="M{x0:.1f},{yt + hgt:.1f} V{yt + rr:.1f} Q{x0:.1f},{yt:.1f} {x0 + rr:.1f},{yt:.1f} H{x0 + bw - rr:.1f} '
                        f'Q{x0 + bw:.1f},{yt:.1f} {x0 + bw:.1f},{yt + rr:.1f} V{yt + hgt:.1f} Z" fill="{PART_COLORS[k]}"/>')
            else:
                svg.add(f'<rect x="{x0:.1f}" y="{yt:.1f}" width="{bw:.1f}" height="{hgt:.1f}" fill="{PART_COLORS[k]}"/>')
            base += val
    (OUT / "zusammensetzung.svg").write_text(svg.done(), encoding="utf-8")


# ---------- month panels ----------
def month_chart(m):
    ym = m["ym"]
    W, H = 560, 366
    dd = days_by_month.get(ym, {})
    pts = [({"med": dd[d]["med"], "min": dd[d]["min"], "max": dd[d]["max"]} if d in dd else None) for d in range(1, m["days_cal"] + 1)]
    real = [p for p in pts if p]
    med_max, med_min = max(p["med"] for p in real), min(p["med"] for p in real)
    top = min(max(p["max"] for p in real), med_max * 2.5)
    bot = min(min(p["min"] for p in real), med_min)
    pad = (top - bot) * 0.06
    y0, y1 = bot - pad, top + pad
    ticks = nice_ticks(y0, y1, 3)

    svg = Svg(W, H, f"Preisverlauf {month_long(ym)}",
              f"Täglicher Medianpreis im {month_long(ym)}: niedrigster {de(m['min'])}, Median {de(m['med'])}, höchster {de(m['max'])} Euro pro kWh.")
    svg.text(20, 30, month_long(ym), size=17, fill=INK, weight="650")
    chips = []
    if m["days_period"] < m["days_cal"]:
        chips.append(("ab " + day_short(first_iso[:10])) if ym == months[0]["ym"] else ("bis " + day_short(last_iso[:10])))
    miss = m["days_period"] - m["days_data"]
    if miss:
        chips.append("1 Tag fehlt" if miss == 1 else f"{miss} Tage fehlen")
    svg.text(W - 20, 30, " · ".join(chips) if chips else "vollständig", anchor="end")
    for x, (k, v) in zip((20, 200, 380), (("Niedrigster", m["min"]), ("Median", m["med"]), ("Höchster", m["max"]))):
        svg.text(x, 56, k, size=11)
        svg.text(x, 76, de(v), size=16, fill=INK, weight="650")
    xt = []
    for d in sorted({1, 10, 20, m["days_cal"]}):
        xt.append((d - 1, str(d), "start" if d == 1 else "end" if d == m["days_cal"] else "middle"))
    plot(svg, pts, 46, W - 16, 96, 212, y0, y1, ticks, xt, "c" + ym.replace("-", ""))
    trend = "zu wenige Tage" if m["trend"] is None else f"{'▲' if m['trend'] > 0 else '▼' if m['trend'] < 0 else '▬'} {abs(m['trend']):.0f} %"
    fixed = m["mean"] - m["parts"]["energie"]
    rows = [("Monatsdurchschnitt", de(m["mean"])),
            ("davon Netz, Abgaben, Steuern", f"{de(fixed)} · {de(fixed / m['mean'] * 100, 0)} %"),
            ("Günstigster Tag", f"{day_short(m['cheap_day'])} · {de(m['cheap_val'])}"),
            ("Teuerster Tag", f"{day_short(m['dear_day'])} · {de(m['dear_val'])}"),
            ("Letzte vs. erste Woche", trend)]
    y = 256
    for k, v in rows:
        svg.text(20, y, k, size=12)
        svg.text(W - 20, y, v, size=12, fill=INK, anchor="end")
        y += 18
    over = [p["max"] for p in pts if p and p["max"] > y1]
    if over:
        svg.text(20, y + 6, f"Höchster Wert {de(max(over))} liegt oberhalb des Diagramms", size=11)
    (OUT / f"monat-{ym}.svg").write_text(svg.done(), encoding="utf-8")


# ---------- readme ----------
def readme():
    tot_days = (date.fromisoformat(last_iso[:10]) - date.fromisoformat(first_iso[:10])).days + 1
    have_hours, exp_hours = int(g["stunden_vorhanden"]), int(g["stunden_moeglich"])
    lines = []
    a = lines.append
    a("# Tibber Strompreise im Verlauf")
    a("")
    a(f"Stundenpreise eines Tibber-Stromtarifs in Hamburg vom {day_full(first_iso[:10])} bis {day_full(last_iso[:10])} "
      f"({thou(have_hours)} Stunden in {len(months)} Monaten), ausgewertet als niedrigster Preis, Median und höchster Preis je Monat "
      "sowie als Tagesverlauf innerhalb jedes Monats. Alle Preise in €/kWh.")
    a("")
    a("> **Abrechnung:** monatlich dynamisch, ohne Tibber Pulse. Für die Rechnung zählt laut Tibber-Rechnung der mit dem Verbrauch gewichtete Monatsdurchschnitt des Börsenpreises, "
      "nicht der einzelne Stunden- oder Viertelstundenpreis. Die Stundenwerte zeigen, wie sich der Preis innerhalb des Monats bewegt hat.")
    a("")
    a("![Niedrigster Preis, Median und höchster Preis je Monat](diagramme/uebersicht.svg)")
    a("")
    a("## Ergebnisse")
    a("")
    a(f"- Niedrigster Preis in einer Stunde: **{de(float(g['niedrigster']))} €/kWh** am {day_full(g['niedrigster_zeitpunkt'][:10])}, {g['niedrigster_zeitpunkt'][11:16]} Uhr.")
    a(f"- Höchster Preis in einer Stunde: **{de(float(g['hoechster']))} €/kWh** am {day_full(g['hoechster_zeitpunkt'][:10])}, {g['hoechster_zeitpunkt'][11:16]} Uhr (siehe Hinweis zu Ausreißern).")
    a(f"- Median aller Stunden: **{de(float(g['median']))} €/kWh**, Durchschnitt {de(float(g['mittelwert']))} €/kWh.")
    a(f"- {g['stunden_negativ']} Stunden hatten einen negativen Stundenmittelwert.")
    a("")
    a("## Monatswerte")
    a("")
    a("| Monat | Niedrigster | Median | Durchschnitt | Höchster | Tage mit Daten |")
    a("|---|---:|---:|---:|---:|---:|")
    for m in months:
        a(f"| {month_long(m['ym'])} | {de(m['min'])} | {de(m['med'])} | {de(m['mean'])} | {de(m['max'])} | {m['days_data']} von {m['days_cal']} |")
    a("")
    a("## Was im Preis steckt")
    a("")
    a("Der Tibber-Preis ist ein Bruttopreis pro kWh. Er setzt sich zusammen aus Energie (Börsenpreis und Beschaffungskosten), "
      "dem Hamburger Netzentgelt, der Konzessionsabgabe, den bundesweiten Umlagen, der Stromsteuer und 19 % Mehrwertsteuer.")
    a("")
    a("![Zusammensetzung des Monatsdurchschnitts](diagramme/zusammensetzung.svg)")
    a("")
    yrs = [r["jahr"] for r in rates]
    a("| Bestandteil (netto, ct/kWh) | " + " | ".join(yrs) + " |")
    a("|---|" + "---:|" * len(yrs))
    for label, col in [("Netzentgelt Hamburg, Arbeitspreis", "netzentgelt_arbeitspreis_ct_kwh"),
                       ("Konzessionsabgabe", "konzessionsabgabe_ct_kwh"),
                       ("KWKG-Umlage", "kwkg_umlage_ct_kwh"), ("Offshore-Netzumlage", "offshore_netzumlage_ct_kwh"),
                       ("§ 19 StromNEV-Umlage, ab 2025 Aufschlag für besondere Netznutzung", "aufschlag_besondere_netznutzung_ct_kwh"),
                       ("Stromsteuer", "stromsteuer_ct_kwh"), ("**Summe der festen Bestandteile**", "summe_netto_ct_kwh")]:
        a(f"| {label} | " + " | ".join(de(float(r[col])) for r in rates) + " |")
    a("| Mehrwertsteuer | " + " | ".join(f"{r['mehrwertsteuer_prozent']} %" for r in rates) + " |")
    a("| Netz-Grundpreis (fester Jahresbetrag, nicht im kWh-Preis) | " + " | ".join(f"{de(float(r['netzentgelt_grundpreis_eur_jahr']), 2)} €" for r in rates) + " |")
    a("")
    shares = [(m["mean"] - m["parts"]["energie"]) / m["mean"] * 100 for m in months if m["days_data"] / m["days_cal"] >= 0.8]
    a(f"Netz, Abgaben und Steuern machen je nach Monat {de(min(shares), 0)} bis {de(max(shares), 0)} % des Monatsdurchschnitts aus.")
    a("")
    a("| Monat | Durchschnitt | Energie | Netzentgelt | Konzessionsabgabe | Umlagen | Stromsteuer | Mehrwertsteuer |")
    a("|---|---:|---:|---:|---:|---:|---:|---:|")
    for m in months:
        a(f"| {month_long(m['ym'])} | {de(m['mean'])} | " + " | ".join(de(m["parts"][k]) for k, _ in PARTS) + " |")
    a("")
    a("Rechenweg: Mehrwertsteuer = Preis × 19/119. Netzentgelt, Konzessionsabgabe, Umlagen und Stromsteuer sind die Nettosätze aus der Tabelle. "
      "Die Energie ist der verbleibende Rest. Die Aufteilung ist eine Rechnung mit veröffentlichten Sätzen, keine Angabe von Tibber. "
      "Werte in €/kWh.")
    a("")
    a("Feste Beträge, also die Tibber-Grundgebühr (laut Rechnungen ab Mai 2024 5,03 € netto im Monat), der Netz-Grundpreis und der Messstellenbetrieb, stecken nicht im Preis pro kWh.")
    a("")
    a("Gegenprobe mit dem öffentlichen Day-Ahead-Börsenpreis ([Energy-Charts](https://www.energy-charts.info/), Gebotszone DE-LU) für jede Stunde: Preis ÷ 1,19 minus alle festen Bestandteile minus Börsenpreis ergibt einen Rest. Vom 20. April 2024 bis 3. Dezember 2026 liegt dieser Rest in 21.286 von 21.906 Stunden (97 %) zwischen 1,71 und 1,91 ct/kWh netto; sein Monatsmedian liegt von Mai 2024 bis Dezember 2026 in jedem Monat zwischen 1,806 und 1,810 ct/kWh, obwohl sich Netzentgelt und Umlagen jedes Jahr geändert haben. Die Änderungen der Sätze von Jahr zu Jahr finden sich damit genau im Preis wieder. Das gilt auch für die Stromsteuer: Eine Senkung im Jahr 2026 hätte den Rest 2026 um den Senkungsbetrag erhöht; er ist gleich geblieben. Vom 23. März bis 19. April 2024 lag der Rest niedriger, bei 1,55 bis 1,59 ct/kWh (Tagesmediane); für diese Zeit lag keine Rechnung vor, die Ursache des Sprungs am 20. April 2024 ist daher nicht geprüft. Der Rest entspricht den „Weiteren Beschaffungskosten“, die Tibber auf den vorliegenden Rechnungen ab Mai 2024 mit 1,81 ct/kWh netto ausweist.")
    a("")
    a("Abgleich mit Tibber-Rechnungen aus neun Monaten zwischen Mai 2024 und September 2026: Sie weisen dieselben Sätze aus wie die Tabelle, darunter die Stromsteuer von 2,05 ct/kWh auch in allen drei Rechnungen aus 2026. Die Umlage für besondere Netznutzung ist dort auf 1,56 ct/kWh gerundet angegeben. Die Rechnungen selbst sind nicht veröffentlicht.")
    a("")
    a("Quellen der Sätze, Stand 3. Dezember 2026. Eingerechnet sind je Jahr die Sätze, die laut diesen Quellen in dem Jahr gelten; künftige Änderungen sind nicht enthalten.")
    a("")
    a("- Netzentgelt: Preisblätter der Hamburger Energienetze GmbH, gültig ab 1.1.2024, 1.1.2025 und 1.1.2026, Zeile „Arbeitspreis“ für SLP-Kunden in der Niederspannung "
      "([Netzentgelte Stromnetz](https://www.hamburger-energienetze.de/partner/marktpartner/energielieferanten/vertragliche-regelungen-stromnetz/netzentgelte-stromnetz), "
      "[Archiv](https://www.hamburger-energienetze.de/partner/marktpartner/energielieferanten/vertragliche-regelungen-stromnetz/netzentgelte-stromnetz/archiv))")
    a("- Konzessionsabgabe: [§ 2 KAV](https://www.gesetze-im-internet.de/kav/__2.html), Höchstsatz für Tarifkunden in Gemeinden über 500.000 Einwohner; "
      "Lieferungen aus der Niederspannung gelten nach Abs. 7 als Tarifkundenlieferungen. Tibber weist auf den Rechnungen genau diesen Satz aus.")
    a("- Offshore-Netzumlage: [Bundesnetzagentur](https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar/O/Offshore-Netzumlage.html)")
    a("- § 19 StromNEV-Umlage und Aufschlag für besondere Netznutzung: [Bundesnetzagentur](https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar/P/Par19_StromNEV_Umlage.html)")
    a("- KWKG-Umlage: [Bundesnetzagentur](https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar/K/KWKG_Umlage.html), Satz für nicht privilegierte Letztverbräuche")
    a("- Stromsteuer: [§ 3 StromStG](https://www.gesetze-im-internet.de/stromstg/__3.html), 20,50 €/MWh (2,05 ct/kWh); dieser Satz gilt für Haushalte im gesamten Zeitraum und auch am 3. Dezember 2026")
    a("- Mehrwertsteuer: Regelsatz 19 % (§ 12 Abs. 1 UStG)")
    a("")
    a("## Verlauf innerhalb der Monate")
    a("")
    a("Linie = Tagesmedian, Band = günstigste bis teuerste Stunde des Tages. Jedes Diagramm hat seine eigene senkrechte Skala; "
      "ein Dreieck am oberen Rand markiert Werte oberhalb des Diagramms.")
    a("")
    a("<table>")
    for i in range(0, len(months), 2):
        a("<tr>")
        for m in months[i:i + 2]:
            a(f'<td><img src="diagramme/monat-{m["ym"]}.svg" alt="Preisverlauf {month_long(m["ym"])}" width="100%"></td>')
        a("</tr>")
    a("</table>")
    a("")
    a("## Interaktive Ansicht")
    a("")
    a("`index.html` zeigt dieselben Diagramme mit Mausanzeige, Tastaturbedienung und umschaltbarer Skala (eigene Skala je Monat oder gleiche Skala für alle). "
      "Die Datei braucht keinen Server: einfach im Browser öffnen.")
    a("")
    a("## Methode und Hinweise")
    a("")
    a("- Datengrundlage sind die stündlichen Mittel-, Minimal- und Maximalwerte des Tibber-Preises. „Niedrigster“ und „Höchster“ sind der günstigste und der teuerste "
      "Einzelpreis innerhalb einer Stunde. Der Median wird über die Stundenmittelwerte des Monats gebildet; jede erfasste Stunde zählt einmal.")
    a(f"- Vollständigkeit: {thou(have_hours)} von {thou(exp_hours)} möglichen Stunden sind vorhanden ({de((exp_hours - have_hours) / exp_hours * 100, 1)} % fehlen). "
      + f"Für {len(days)} von {tot_days} Tagen liegen Stundenwerte vor. Der März 2024 beginnt am 23., der Dezember 2026 endet am 3.; beide Monate sind unvollständig. "
      "Monate mit weniger als 80 % der Tage sind im Übersichtsdiagramm mit einem hohlen Punkt markiert.")
    a("- Der Juni 2024 enthält den höchsten Wert, 2,996 €/kWh um 06:00 Uhr am 26. Juni, gefolgt von 2,366 um 20:00 Uhr am selben Tag. "
      "Die Stundenmittel davor und danach liegen zwischen 0,70 und 1,43. Ursache: Wegen eines technischen Fehlers bei EPEX SPOT am 25. Juni 2024 lief die Day-Ahead-Auktion für den 26. Juni in der Region Zentralwesteuropa (CWE) entkoppelt, als lokale Auktion ohne grenzüberschreitende Kapazität; EPEX SPOT bestätigt, dass die Preise nach den Marktregeln korrekt berechnet wurden ([Pressemitteilung vom 26. Juni 2024](https://www.epexspot.com/sites/default/files/download_center_files/2024-06-26_EPEXSPOT_Statement%20on%20partial%20decoupling_Final_0.pdf)). Die aufgezeichneten Preise des Tages entsprechen einem Börsenpreis von bis zu rund 2.330 €/MWh; die [ZfK](https://www.zfk.de/energie/strom/2300-euro-pro-mwh-boersenfehler-laesst-strompreise-hochschiessen) berichtete am selben Tag von zeitweise über 2.300 €/MWh. Energy-Charts zeigt für diesen Tag dagegen 77 bis 134 €/MWh. Tibber rechnet laut Rechnung mit dem EPEX-Day-Ahead-Preis. Die Rechnung für Juni 2024 weist einen Börsenpreis von 8,52 ct/kWh netto aus; das passt zu den aufgezeichneten Preisen (daraus abgeleiteter einfacher Monatsmittelwert 8,55) und nicht zu Energy-Charts (7,29). Die Preise dieses Tages sind demnach in die Abrechnung eingegangen.")
    a("- Abgleich mit dem Börsenpreis: Ab dem 20. April 2024 weichen 389 von 21.906 Stunden (1,8 %) um mehr als 0,2 ct/kWh netto vom erwarteten Preis ab: 23 Stunden am 26. Juni 2024 (entkoppelte EPEX-Auktion, siehe oben); 87 Stunden vom 16. bis 22. März 2025, in dieser Zeit blieb der aufgezeichnete Preis einmal 23 Stunden lang bei 0,287 und einmal 66 Stunden lang bei 0,389 €/kWh stehen, während der Börsenpreis zwischen −15 und 280 €/MWh schwankte; 10 Stunden am 1. Oktober 2025, dem ersten Tag mit Viertelstundenpreisen in den Börsendaten; 241 Stunden vom 27. März bis 10. Mai 2026, davon 197 um weniger als 1 ct/kWh; dazu 28 einzelne Stunden. Diese Stunden sind so aufgezeichnet und in allen Werten unverändert enthalten.")
    a("- Der Durchschnitt auf dieser Seite ist der einfache Mittelwert aller Stundenpreise des Monats. Abgerechnet wird laut Tibber-Rechnung der mit dem Verbrauch gewichtete Monatsdurchschnitt des Day-Ahead-Börsenpreises; der Preis auf der Rechnung kann deshalb vom Durchschnitt hier abweichen.")
    a("- „Letzte vs. erste Woche“ vergleicht den Mittelwert der Tagesmediane der letzten sieben mit dem der ersten sieben Tage des Monats.")
    a("- Veröffentlicht sind nur Tages- und Monatswerte, keine Rohdaten und keine Zähler-, Adress- oder Personenangaben. "
      "Genannt ist nur die Stadt (Hamburg), weil Hamburger Netzentgelt und Konzessionsabgabe Teil des Preises sind.")
    a("")
    a("## Dateien")
    a("")
    a("- `data/monatlich.csv`, `data/taeglich.csv`, `data/gesamt.csv`: die ausgewerteten Werte (Dezimalpunkt, Preise in €/kWh)")
    a("- `data/preisbestandteile.csv`: Netzentgelt, Konzessionsabgabe, Umlagen, Stromsteuer und Mehrwertsteuer je Jahr (ct/kWh netto)")
    a("- `diagramme/`: alle Diagramme als SVG")
    a("- `index.html`: interaktive Ansicht")
    a("- `tools/diagramme_erzeugen.py`: erzeugt `diagramme/` und diese README aus den CSV-Dateien (nur Python-Standardbibliothek)")
    a("")
    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")


overview()
mix_chart()
for m in months:
    month_chart(m)
readme()
print("fertig:", len(list(OUT.glob("*.svg"))), "Diagramme")
