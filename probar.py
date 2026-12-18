#!/usr/bin/env python3
"""
Prueba todas las calculadoras con sus valores por defecto usando Node.js
y muestra el primer resultado de cada una. Falla si alguna da error o NaN.

Uso: python3 probar.py
"""
import datetime
import json
import subprocess
import sys

from fabrica import cargar_calculadoras

HOY = datetime.date.today().isoformat()


def valores(c):
    v = {}
    for campo in c["campos"]:
        val = campo.get("valor", "")
        if campo.get("tipo") == "fecha" and val == "hoy":
            val = HOY
        v[campo["id"]] = val
    return v


def main():
    calcs = cargar_calculadoras()
    js = "var fallos = 0;\n"
    for c in calcs:
        js += (
            f"try {{ var f = function (v) {{ {c['calculo']} }};\n"
            f"  var r = f({json.dumps(valores(c))});\n"
            f"  if (typeof r === 'string') {{ console.log('AVISO  {c['slug']}: ' + r); }}\n"
            f"  else {{ var mal = r.filter(function (x) {{ return typeof x[1] === 'number' && !isFinite(x[1]); }});\n"
            f"    if (mal.length) {{ fallos++; console.log('FALLO  {c['slug']}: ' + JSON.stringify(mal)); }}\n"
            f"    else console.log('ok     {c['slug']}: ' + r[0][0] + ' = ' + r[0][1]); }}\n"
            f"}} catch (e) {{ fallos++; console.log('ERROR  {c['slug']}: ' + e.message); }}\n"
        )
    js += "process.exit(fallos ? 1 : 0);\n"
    # El código va por la entrada estándar: con muchas calculadoras no cabe como argumento.
    res = subprocess.run(["node", "-"], input=js, capture_output=True, text=True)
    print(res.stdout + res.stderr)
    sys.exit(res.returncode)


if __name__ == "__main__":
    main()
