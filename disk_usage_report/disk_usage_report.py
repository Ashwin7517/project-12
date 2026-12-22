"""Report disk usage with human-readable sizes."""
import argparse
import shutil


def format_bytes(n):
    value = float(n)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if value < 1024 or unit == "TB":
            return f"{value:.1f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024


def report(path):
    u = shutil.disk_usage(path)
    percent = u.used / u.total * 100 if u.total else 0
    return {"path": path, "total": u.total, "used": u.used, "free": u.free, "percent": percent}


def main():
    p = argparse.ArgumentParser(description="Disk usage report")
    p.add_argument("paths", nargs="*", default=["."])
    a = p.parse_args()
    for path in a.paths:
        r = report(path)
        print(f"{r['path']}: {format_bytes(r['used'])} / {format_bytes(r['total'])} "
              f"({r['percent']:.1f}% used, {format_bytes(r['free'])} free)")


if __name__ == "__main__":
    main()
