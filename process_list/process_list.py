"""Lightweight process listing using Linux /proc (no external dependencies)."""
import argparse
from pathlib import Path


def parse_status(text):
    info = {}
    for line in text.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            info[key.strip()] = value.strip()
    return info


def list_processes(proc_root="/proc"):
    procs = []
    for entry in Path(proc_root).iterdir():
        if not entry.name.isdigit():
            continue
        try:
            info = parse_status((entry / "status").read_text(encoding="utf-8", errors="replace"))
        except OSError:
            continue
        procs.append({"pid": int(entry.name), "name": info.get("Name", "?"),
                      "state": info.get("State", "?"), "vm_kb": info.get("VmRSS", "?")})
    return procs


def main():
    p = argparse.ArgumentParser(description="List running processes")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--sort", choices=["pid", "name", "memory"], default="pid")
    a = p.parse_args()
    procs = list_processes()
    if a.sort == "name":
        procs.sort(key=lambda x: x["name"].lower())
    elif a.sort == "memory":
        procs.sort(key=lambda x: int(x["vm_kb"].split()[0]) if x["vm_kb"].split()[0].isdigit() else 0,
                   reverse=True)
    else:
        procs.sort(key=lambda x: x["pid"])
    print(f"{'PID':>7}  {'STATE':<6}  {'MEM':>10}  NAME")
    for proc in procs[:a.limit]:
        print(f"{proc['pid']:>7}  {proc['state']:<6}  {proc['vm_kb']:>10}  {proc['name']}")


if __name__ == "__main__":
    main()
