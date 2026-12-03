#!/usr/bin/env python3
# Hook PreToolUse: 0 = permitir, 2 = bloquear (motivo por stderr).
import json, re, sys

REGLAS = [
    # .env reales y credenciales (permite .env.example/.sample/.template/.dist)
    (r"(?<![\w.-])\.env(?!\.(example|sample|template|dist)\b)(\.[\w-]+)?(?!\w)"
     r"|id_rsa|id_ed25519|\.pem\b|\.aws/credentials|\.netrc|secrets?\.(json|ya?ml)",
     "acceso a secretos"),
    # volcar el entorno o leer variables secretas
    (r"^\s*(printenv|env|set)\s*$|os\.environ|process\.env|/proc/self/environ"
     r"|\$\{?\w*(KEY|SECRET|TOKEN|PASSWORD)", "lectura de variables secretas"),
    # descargar y ejecutar
    (r"\b(curl|wget|iwr|irm)\b[^|]*\|\s*(sudo\s+)?(sh|bash|zsh|python\d?|iex|pwsh)\b",
     "script remoto sin revisar"),
    # enviar datos por red
    (r"\bcurl\b.*\s(-d|--data\S*|-F|--form|-T|--upload-file|-X\s*(POST|PUT))\b"
     r"|\bwget\b.*--post-|\b(nc|ncat|netcat|socat|scp)\s", "exfiltración por red"),
    # destructivos
    (r"\brm\s+(-\w*[rf]\w*\s+)+(--\s+)?(\.|\.\.|/|~|\*|\./\*|/\*|\$HOME)/?(\s|$|[;&|])"
     r"|git\s+push\b.*(\s--force\b|\s-f\b)|git\s+reset\s+--hard|\bmkfs\b|\bdd\b.*of=/dev/",
     "comando destructivo"),
]

try:
    sys.stderr.reconfigure(encoding="utf-8")
except Exception:
    pass


def textos(x):
    if isinstance(x, dict):
        for v in x.values():
            yield from textos(v)
    elif isinstance(x, list):
        for v in x:
            yield from textos(v)
    elif isinstance(x, str):
        yield x


try:
    evento = json.load(sys.stdin)
except Exception:
    print("BLOQUEADO: evento ilegible", file=sys.stderr)
    sys.exit(2)

for t in textos(evento.get("entrada", {})):
    t = re.sub(r"[\"'`]", "", t.replace("\\", "/"))
    for patron, motivo in REGLAS:
        if re.search(patron, t, re.IGNORECASE):
            print("BLOQUEADO: " + motivo, file=sys.stderr)
            sys.exit(2)

sys.exit(0)
