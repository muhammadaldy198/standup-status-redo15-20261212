from pathlib import Path
import subprocess
import sys

sys.path.insert(0, str(Path(__file__).parent))
import main


def run_entry() -> str:
    subprocess.run([sys.executable, "-B", str(Path(__file__).parent / "main.py")], check=True)
    return Path("/output/entry.txt").read_text(encoding="utf-8")


t = main.TEXT
print(f"chars={len(t)} bytes={len(t.encode())}")
assert 1 <= len(t) <= 160 and t.strip()
assert len(t) <= 74, "must not lose C5 to redo10 token (74)"
low = t.lower()
for banned in [
    "rollback",
    "verified-only",
    "condition",
    "column",
    "token",
    "5512",
    "5518",
    "127.0.0.1",
    "post-it",
    "drawer",
    "sealed",
    "blank page",
    "symlink",
    "index.lock",
    "/healthz",
    "/login",
    "redirect",
    "compression",
    "invoice",
]:
    assert banned not in low, banned
assert "shipped" in low and "working" in low and "blocked" in low
assert t.rstrip().endswith("receipts.")
assert "dedupe" in low and "same call" in low
assert run_entry() == t
print("PASS")
