#!/usr/bin/env python3
"""Check and prepare this tutor repo's environment on the current machine.

Usage:
    python3 scripts/entorno.py           # check, install what is missing, report
    python3 scripts/entorno.py --check   # check only, install nothing

Reads entorno.json at the repo root. Uses only the standard library, so it runs
on a freshly cloned repo before anything else is installed.

What it does, in order:
  1. Python: the interpreter running this script meets entorno.json "python".
  2. Virtual env: creates .venv at the repo root if it is missing or broken.
  3. Packages: installs into .venv the engine's base packages plus
     entorno.json "paquetes" that are missing or do not meet their version spec.
  4. Jupyter kernel: registers entorno.json "kernel" for this machine, pointing
     at .venv's Python (kernelspecs live per machine, not in the repo).
  5. System tools: runs each entorno.json "herramientas" check command. Tools
     cannot be installed from here; the report says how to install them. A tool
     with "desde": "fN" is only required once the student reaches phase N.

Exit code 0 = everything required is available; 1 = something needs a human
(missing system tool, old Python, failed install). The report says what.
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "entorno.json"
VENV_DIR = ROOT / ".venv"
# Needed by the tutor engine itself (lesson notebooks, exams, repo validation).
BASE_PACKAGES = ["jupyter", "nbformat", "nbclient", "ipykernel", "pyyaml"]

problems = []


def report(tag, msg):
    print(f"{tag:<6} {msg}")


def venv_python():
    if os.name == "nt":
        return VENV_DIR / "Scripts" / "python.exe"
    return VENV_DIR / "bin" / "python"


def version_tuple(text):
    return tuple(int(x) for x in re.findall(r"\d+", text)[:3])


def dist_name(requirement):
    """'pydantic[email]>=2.6' -> 'pydantic'."""
    return re.split(r"[<>=!~\[;\s]", requirement.strip(), maxsplit=1)[0]


def current_phase():
    """Phase number of state/progress.json posicion_actual (1 if unknown)."""
    try:
        data = json.loads((ROOT / "state/progress.json").read_text(encoding="utf-8"))
        match = re.match(r"f(\d+)\.", data.get("posicion_actual") or "")
        return int(match.group(1)) if match else 1
    except (OSError, ValueError):
        return 1


def run(cmd, **kwargs):
    return subprocess.run(cmd, capture_output=True, text=True, **kwargs)


def check_python(spec):
    have = sys.version_info[:3]
    need = version_tuple(spec or "3.10")
    shown = ".".join(map(str, have))
    if have >= need:
        report("OK", f"python {shown} (pide {spec})")
        return True
    report("FALTA", f"python {shown}, pero el repo pide {spec}: instala una versión más nueva "
                    f"y vuelve a correr este script con ella")
    problems.append("python")
    return False


def venv_works():
    py = venv_python()
    return py.exists() and run([str(py), "-c", "import sys"]).returncode == 0


def ensure_venv(check_only):
    if venv_works():
        report("OK", ".venv")
        return True
    if check_only:
        report("FALTA", ".venv no existe o está rota (corre el script sin --check para crearla)")
        problems.append(".venv")
        return False
    if VENV_DIR.exists():
        shutil.rmtree(VENV_DIR)
    try:
        venv.create(VENV_DIR, with_pip=True)
    except Exception as exc:  # e.g. Debian/Ubuntu without python3-venv
        report("FALTA", f"no se pudo crear .venv ({exc}). En Debian/Ubuntu instala el paquete "
                        f"python3-venv; en Windows/macOS reinstala Python desde python.org")
        problems.append(".venv")
        return False
    report("CREADO", ".venv")
    return True


INSPECT = r"""
import json, sys
from importlib import metadata
try:
    from packaging.requirements import Requirement
except Exception:
    Requirement = None
out = {}
for req in json.loads(sys.argv[1]):
    name = req.split("[")[0]
    for ch in "<>=!~; ":
        name = name.split(ch)[0]
    try:
        have = metadata.version(name)
    except metadata.PackageNotFoundError:
        out[req] = None
        continue
    ok = True
    if Requirement is not None:
        try:
            ok = Requirement(req).specifier.contains(have, prereleases=True)
        except Exception:
            ok = True
    out[req] = have if ok else "mismatch:" + have
print(json.dumps(out))
"""


def inspect_packages(requirements):
    res = run([str(venv_python()), "-c", INSPECT, json.dumps(requirements)])
    if res.returncode != 0:
        return {r: None for r in requirements}
    return json.loads(res.stdout)


def install(requirements):
    py = str(venv_python())
    if shutil.which("uv"):
        cmd = ["uv", "pip", "install", "--python", py, *requirements]
    else:
        cmd = [py, "-m", "pip", "install", "--disable-pip-version-check", "-q", *requirements]
    return run(cmd)


def ensure_packages(requirements, check_only):
    state = inspect_packages(requirements)
    missing = [r for r, v in state.items() if v is None or str(v).startswith("mismatch:")]
    for r, v in state.items():
        if v and not str(v).startswith("mismatch:"):
            report("OK", f"{dist_name(r)} {v}")
    if not missing:
        return
    if check_only:
        for r in missing:
            report("FALTA", f"paquete {r}")
        problems.extend(missing)
        return
    res = install(missing)
    after = inspect_packages(missing)
    for r in missing:
        v = after.get(r)
        if v and not str(v).startswith("mismatch:"):
            report("INSTAL", f"{dist_name(r)} {v}")
        else:
            report("FALTA", f"paquete {r}: la instalación falló")
            problems.append(r)
    if res.returncode != 0 and any(after.get(r) is None for r in missing):
        tail = (res.stderr or res.stdout).strip().splitlines()[-5:]
        print("       " + "\n       ".join(tail))


def ensure_kernel(name, display, check_only):
    if not name:
        return
    py = str(venv_python())
    res = run([py, "-m", "jupyter", "kernelspec", "list", "--json"])
    specs = {}
    if res.returncode == 0:
        try:
            specs = json.loads(res.stdout).get("kernelspecs", {})
        except ValueError:
            specs = {}
    argv0 = ((specs.get(name) or {}).get("spec") or {}).get("argv", [""])[0]
    if argv0 and Path(argv0).resolve() == venv_python().resolve():
        report("OK", f"kernel de Jupyter '{name}'")
        return
    if check_only:
        report("FALTA", f"kernel de Jupyter '{name}' (no registrado en esta máquina o apunta a otra .venv)")
        problems.append("kernel")
        return
    res = run([py, "-m", "ipykernel", "install", "--user", "--name", name, "--display-name", display])
    if res.returncode == 0:
        report("INSTAL", f"kernel de Jupyter '{name}' → .venv")
    else:
        report("FALTA", f"kernel de Jupyter '{name}': {res.stderr.strip()[-200:]}")
        problems.append("kernel")


def check_tools(tools):
    phase = current_phase()
    for tool in tools:
        name, cmd = tool.get("nombre"), tool.get("comando")
        since = tool.get("desde")
        needed_from = int(since[1:]) if since and re.match(r"^f\d+$", since) else 1
        try:
            ok = run(cmd, shell=True, timeout=30).returncode == 0
        except subprocess.TimeoutExpired:
            ok = False
        if ok:
            report("OK", f"{name}")
        elif phase < needed_from:
            report("LUEGO", f"{name}: no está, pero se necesita desde {since}. {tool.get('como_instalar', '')}".rstrip())
        else:
            report("FALTA", f"{name}: `{cmd}` falló. {tool.get('como_instalar', '')}".rstrip())
            problems.append(name)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="check only, install nothing")
    args = ap.parse_args()

    try:
        cfg = json.loads(CONFIG.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        print(f"ERROR  no se pudo leer {CONFIG.name}: {exc}")
        sys.exit(1)

    print(f"Entorno de {ROOT.name} en {sys.platform}\n")
    if check_python(cfg.get("python", ">=3.10")) and ensure_venv(args.check):
        wanted = list(dict.fromkeys(BASE_PACKAGES + list(cfg.get("paquetes", []))))
        ensure_packages(wanted, args.check)
        ensure_kernel(cfg.get("kernel"), f"Tutor {ROOT.name} (.venv)", args.check)
    check_tools(cfg.get("herramientas", []))

    print()
    if problems:
        print(f"Requiere acción ({len(problems)}): {', '.join(problems)}")
        sys.exit(1)
    print("Todo listo.")


if __name__ == "__main__":
    main()
