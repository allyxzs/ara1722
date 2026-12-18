import argparse, json, sys
from .core import analyze, chart_svg, demo_input
from .server import serve

TITLES = {"en": "ARA 1722 — Hydration Planner (demo, 2026-12-18)",
          "pt": "ARA 1722 — Planejador de Hidratação (demo, 2026-12-18)",
          "es": "ARA 1722 — Planificador de Hidratación (demo, 2026-12-18)"}

def show(report, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for line in report["lines"]:
        print(line)

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1722 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1722")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    args = ap.parse_args(argv)
    try:
        if args.cmd == "demo":
            show(analyze(demo_input()), args.lang); return 0
        if args.cmd == "plan":
            if not args.arg:
                print("usage: ara1722 plan exemplo/sessao.json", file=sys.stderr); return 2
            with open(args.arg, encoding="utf-8") as fh:
                show(analyze(json.load(fh)), args.lang)
            return 0
        if args.cmd == "grafico":
            out = args.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(chart_svg())
            print("wrote", out); return 0
        if args.cmd == "serve":
            serve(); return 0
    except (ValueError, KeyError, TypeError) as e:
        print("error:", e, file=sys.stderr); return 1
    return 2
