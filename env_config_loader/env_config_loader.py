"""Parse .env files with ${VAR} interpolation and typed accessors."""
import argparse
import os
import re
from pathlib import Path

LINE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*?)\s*$")
INTERP = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")


def parse_env(text, environ=None):
    environ = environ or {}
    values = dict(environ)
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        m = LINE.match(line)
        if not m:
            continue
        key, raw = m.groups()
        raw = raw.strip()
        if raw[:1] in ("'", '"'):
            quote = raw[0]
            end = raw.find(quote, 1)
            val = raw[1:end] if end != -1 else raw[1:]
        else:
            val = raw.split(" #", 1)[0].strip()
        values[key] = INTERP.sub(lambda x: values.get(x.group(1), ""), val)
    return values


def get_typed(config, key, cast=str, default=None):
    raw = config.get(key)
    if raw is None:
        return default
    try:
        return cast(raw)
    except (ValueError, TypeError):
        return default


def main():
    p = argparse.ArgumentParser(description="Load and query a .env file")
    p.add_argument("file")
    p.add_argument("--get", help="key to print")
    p.add_argument("--type", choices=["str", "int", "float", "bool"], default="str")
    a = p.parse_args()
    cfg = parse_env(Path(a.file).read_text(encoding="utf-8"), os.environ)
    if a.get:
        casts = {"str": str, "int": int, "float": float,
                 "bool": lambda v: v.lower() in ("1", "true", "yes", "on")}
        print(get_typed(cfg, a.get, casts[a.type]))
    else:
        for key, value in sorted(cfg.items()):
            if key in os.environ:
                continue
            print(f"{key}={value}")


if __name__ == "__main__":
    main()
