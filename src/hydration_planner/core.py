"""Core of ARA 1722 Hydration Planner.

Estimates sweat rate from intensity and temperature (or a measured rate),
then plans fluids and electrolytes before/during/after a session with a
capped intake rate. Planning estimates only -- not medical advice.
Standard library only, deterministic, offline.
"""
import math

BASE_RATE = {"easy": 0.5, "moderate": 0.8, "hard": 1.1}  # L/h at 20 C
INTAKE_CAP_L_H = 0.8
BOTTLE_L = 0.75
DEFAULT_SODIUM_MG_L = 800.0
DRINK_SODIUM_MG_L = 500.0

def sweat_rate_l_h(intensity, temp_c, measured=None):
    if measured is not None:
        rate = float(measured)
        if not 0.1 <= rate <= 3.0:
            raise ValueError("sweat_rate_l_h must be 0.1..3.0")
        return round(rate, 3)
    if intensity not in BASE_RATE:
        raise ValueError("intensity must be easy|moderate|hard")
    factor = 1.0 + max(0.0, float(temp_c) - 20.0) * 0.03 + min(0.0, float(temp_c) - 20.0) * 0.01
    return round(BASE_RATE[intensity] * max(0.5, factor), 3)

def analyze(data):
    if not isinstance(data, dict):
        raise ValueError("input must be a JSON object")
    mass = float(data.get("mass_kg", 70))
    duration = float(data.get("duration_min", 60))
    temp = float(data.get("temp_c", 24))
    intensity = str(data.get("intensity", "moderate")).lower()
    if not 30 <= mass <= 200:
        raise ValueError("mass_kg must be 30..200")
    if not 10 <= duration <= 720:
        raise ValueError("duration_min must be 10..720")
    if not -10 <= temp <= 45:
        raise ValueError("temp_c must be -10..45")
    rate = sweat_rate_l_h(intensity, temp, data.get("sweat_rate_l_h"))
    sodium_mg_l = float(data.get("sodium_mg_l", DEFAULT_SODIUM_MG_L))
    if not 100 <= sodium_mg_l <= 2000:
        raise ValueError("sodium_mg_l must be 100..2000")
    hours = duration / 60.0
    sweat_loss = rate * hours
    intake_rate = min(INTAKE_CAP_L_H, rate * 0.75)
    if duration < 45:
        intake_rate = min(intake_rate, 0.4)
    during = intake_rate * hours
    deficit = max(0.0, sweat_loss - during)
    deficit_pct = deficit / mass * 100.0
    pre_ml = round(5.0 * mass)
    post = deficit * 1.4
    bottles = math.ceil(during / BOTTLE_L) if during > 0 else 0
    sip_ml = round(intake_rate * 250)
    sodium_loss = round(sweat_loss * sodium_mg_l)
    sodium_drink = round(during * DRINK_SODIUM_MG_L)
    if deficit_pct > 2.0:
        warning = "deficit"
    elif temp >= 30:
        warning = "heat"
    elif duration >= 150:
        warning = "long"
    else:
        warning = "ok"
    timeline = []
    step = 15 if duration <= 180 else 30
    t = step
    while t <= duration:
        timeline.append({"minute": int(t), "cumulative_ml": round(intake_rate * t / 60.0 * 1000)})
        t += step
    lines = [
        f"session {duration:.0f} min · {temp:.0f} C · {intensity} · {mass:.0f} kg",
        f"sweat rate {rate:.2f} L/h · sweat loss {sweat_loss:.2f} L",
        f"before {pre_ml} ml · during {during:.2f} L ({intake_rate:.2f} L/h, {sip_ml} ml every 15 min)",
        f"bottles of 750 ml to carry: {bottles}",
        f"deficit {deficit:.2f} L ({deficit_pct:.1f}% of body mass) · after {post:.2f} L",
        f"sodium lost ~{sodium_loss} mg · sodium in drink ~{sodium_drink} mg",
        f"warning: {warning}",
    ]
    return {
        "agent": "ara1722", "date": "2026-12-18",
        "sweat_rate_l_h": rate, "sweat_loss_l": round(sweat_loss, 2),
        "pre_ml": pre_ml, "during_l": round(during, 2),
        "intake_rate_l_h": round(intake_rate, 2), "sip_ml": sip_ml,
        "bottles_750ml": bottles, "deficit_l": round(deficit, 2),
        "deficit_pct": round(deficit_pct, 2), "post_l": round(post, 2),
        "sodium_loss_mg": sodium_loss, "sodium_drink_mg": sodium_drink,
        "warning": warning, "timeline": timeline, "lines": lines,
        "metrics": [
            {"k": "sweat", "v": f"{sweat_loss:.2f} L"},
            {"k": "during", "v": f"{during:.2f} L"},
            {"k": "deficit", "v": f"{deficit_pct:.1f}%"},
            {"k": "bottles", "v": str(bottles)},
        ],
        "rows": [
            {"k": "pre", "v": f"{pre_ml} ml"},
            {"k": "rate", "v": f"{rate:.2f} L/h"},
            {"k": "intake_rate", "v": f"{intake_rate:.2f} L/h"},
            {"k": "sip", "v": f"{sip_ml} ml"},
            {"k": "post", "v": f"{post:.2f} L"},
            {"k": "sodium_loss", "v": f"{sodium_loss} mg"},
            {"k": "sodium_drink", "v": f"{sodium_drink} mg"},
            {"k": "warning", "v": "@rec_" + warning},
        ],
        "hero": {"values": [round(pre_ml / 1000, 2), round(during, 2), round(post, 2),
                            round(sodium_loss / 1000, 2)],
                 "labels": ["before", "during", "after", "sodium"]},
    }

def demo_input():
    return {"mass_kg": 70, "duration_min": 120, "temp_c": 28, "intensity": "hard"}

def chart_svg(data=None):
    r = analyze(data or demo_input())
    tl = r["timeline"] or [{"minute": 15, "cumulative_ml": 0}]
    max_ml = max(max(p["cumulative_ml"] for p in tl), r["sweat_loss_l"] * 1000, 1)
    max_min = max(p["minute"] for p in tl)
    def xy(minute, ml):
        return 80 + minute / max_min * 720, 380 - ml / max_ml * 290
    intake = " ".join(f"{xy(p['minute'], p['cumulative_ml'])[0]:.1f},{xy(p['minute'], p['cumulative_ml'])[1]:.1f}" for p in tl)
    sweat = " ".join(f"{xy(p['minute'], r['sweat_rate_l_h'] * p['minute'] / 60 * 1000)[0]:.1f},{xy(p['minute'], r['sweat_rate_l_h'] * p['minute'] / 60 * 1000)[1]:.1f}" for p in tl)
    out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 460" role="img" aria-label="Hydration timeline">',
           '<rect width="880" height="460" fill="#141003"/>',
           '<text x="40" y="46" font-family="sans-serif" font-size="24" font-weight="700" fill="#fffbeb">ARA 1722 — Sweat vs. drinking timeline</text>',
           f'<text x="40" y="76" font-family="sans-serif" font-size="15" fill="#d8c49a">sweat {r["sweat_loss_l"]:.2f} L · drink {r["during_l"]:.2f} L · deficit {r["deficit_pct"]:.1f}% · {r["bottles_750ml"]} bottles</text>',
           f'<polyline points="{sweat}" fill="none" stroke="#fbbf24" stroke-width="5" stroke-linejoin="round"/>',
           f'<polyline points="{intake}" fill="none" stroke="#38bdf8" stroke-width="5" stroke-linejoin="round"/>']
    for p in tl:
        x, y = xy(p["minute"], p["cumulative_ml"])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#38bdf8" stroke="#ffffff" stroke-width="2"/>')
        out.append(f'<text x="{x-16:.1f}" y="416" font-family="sans-serif" font-size="13" fill="#d8c49a">{p["minute"]}m</text>')
    out.append('<text x="640" y="120" font-family="sans-serif" font-size="15" fill="#fbbf24">sweat loss</text>')
    out.append('<text x="640" y="146" font-family="sans-serif" font-size="15" fill="#38bdf8">cumulative intake</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"
