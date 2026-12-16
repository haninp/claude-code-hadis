#!/usr/bin/env python3
"""Pasang kumpulan hadis sebagai teks loading (spinner) di Claude Code.

  python3 install.py              pasang / perbarui (bahasa Indonesia)
  python3 install.py --lang en    pasang versi bahasa Inggris
  python3 install.py --dry-run    lihat hasilnya tanpa menulis apa pun
  python3 install.py --check      validasi hadis.json saja
  python3 install.py --uninstall  kembali ke teks loading bawaan
"""
import argparse
import json
import os
import shutil
import sys
from datetime import datetime
from pathlib import Path

DATA = Path(__file__).resolve().parent / "hadis.json"


# bahasa -> (kunci di hadis.json, awalan sumber)
BAHASA = {"id": ("teks", "HR. "), "en": ("en", "")}


def baca_hadis(bahasa):
    try:
        data = json.loads(DATA.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"hadis.json tidak bisa dibaca: {e}")
    if not isinstance(data, list) or not data:
        sys.exit("hadis.json harus berupa daftar yang tidak kosong")
    hasil = []
    for i, h in enumerate(data, 1):
        for kunci in ("teks", "en", "sumber"):
            nilai = h.get(kunci) if isinstance(h, dict) else None
            if not isinstance(nilai, str) or not nilai.strip():
                sys.exit(f"hadis ke-{i}: '{kunci}' wajib diisi")
            if not nilai.isprintable():
                sys.exit(f"hadis ke-{i}: '{kunci}' memuat enter atau karakter kontrol")
        kunci_teks, awalan = BAHASA[bahasa]
        hasil.append(f"{h[kunci_teks].strip()} ({awalan}{h['sumber'].strip()})")
    return hasil


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--check", action="store_true")
    g.add_argument("--uninstall", action="store_true")
    p.add_argument("--lang", choices=sorted(BAHASA), default="id")
    a = p.parse_args()

    verbs = [] if a.uninstall else baca_hadis(a.lang)
    if a.check:
        print(f"OK: {len(verbs)} hadis valid")
        return
    if a.dry_run:
        print("\n".join(verbs))
        return

    folder = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
    path = (folder / "settings.json").resolve()
    settings = {}
    if path.exists():
        try:
            settings = json.loads(path.read_text(encoding="utf-8") or "{}")
        except ValueError as e:
            sys.exit(f"{path} bukan JSON yang valid, tidak ada yang diubah: {e}")
        if not isinstance(settings, dict):
            sys.exit(f"{path} bukan objek JSON, tidak ada yang diubah")
    elif a.uninstall:
        print("settings.json belum ada, tidak ada yang perlu dihapus")
        return

    if a.uninstall:
        if settings.pop("spinnerVerbs", None) is None:
            print("spinnerVerbs tidak terpasang, tidak ada yang diubah")
            return
    else:
        settings["spinnerVerbs"] = {"mode": "replace", "verbs": verbs}

    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        cap = datetime.now().strftime("%Y%m%d-%H%M%S-%f")
        cadangan = path.with_name(f"settings.json.backup-{cap}")
        shutil.copy2(path, cadangan)
        print(f"Cadangan: {cadangan}")
    tmp = path.with_name("settings.json.tmp")
    tmp.write_text(json.dumps(settings, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if path.exists():
        shutil.copymode(path, tmp)
    os.replace(tmp, path)
    pesan = "Dihapus." if a.uninstall else f"Terpasang: {len(verbs)} hadis."
    print(f"{pesan} Mulai ulang Claude Code untuk melihat hasilnya.")


if __name__ == "__main__":
    main()
