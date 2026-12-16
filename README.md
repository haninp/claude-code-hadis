# claude-code-hadis

**Bahasa Indonesia** · [English](README.en.md)

Ganti teks loading di [Claude Code](https://claude.com/claude-code) ("Thinking…", "Pondering…", dan sejenisnya) dengan hadis shahih riwayat Imam Bukhari dan Imam Muslim. Selagi menunggu AI bekerja, ada yang baik untuk dibaca.

```
✻ Setiap kebaikan adalah sedekah (HR. Bukhari 6021)…
```

Kumpulan hadisnya ada di [`hadis.json`](hadis.json) dan terbuka untuk dikoreksi, ditambah, atau diganti oleh siapa saja. Lihat [CONTRIBUTING.md](CONTRIBUTING.md).

## Cara pasang

Pilih salah satu.

### Cara 1: minta Claude Code yang memasang (paling mudah)

Buka Claude Code, tempel kalimat ini:

```text
Clone https://github.com/haninp/claude-code-hadis ke folder home saya,
baca install.py-nya dulu, jalankan dengan --dry-run, lalu kalau aman pasang.
```

### Cara 2: terminal

Butuh `git` dan Python 3.8+. Tidak ada library tambahan.

**macOS / Linux**

```bash
git clone https://github.com/haninp/claude-code-hadis.git
cd claude-code-hadis
python3 install.py --dry-run   # lihat dulu hadis yang akan dipasang
python3 install.py             # pasang
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/haninp/claude-code-hadis.git
cd claude-code-hadis
py install.py --dry-run
py install.py
```

Mau hadisnya tampil dalam bahasa Inggris? Tambahkan `--lang en`, misalnya `python3 install.py --lang en`.

Mulai ulang Claude Code, selesai.

### Cara 3: manual, tanpa script

1. Buka berkas setting Claude Code:
   - macOS / Linux: `~/.claude/settings.json`
   - Windows: `%USERPROFILE%\.claude\settings.json`
2. Tambahkan kunci `spinnerVerbs` di dalam objek JSON yang sudah ada (jangan hapus setting lain):

   ```json
   {
     "spinnerVerbs": {
       "mode": "replace",
       "verbs": [
         "Jangan marah (HR. Bukhari 6116)",
         "Setiap kebaikan adalah sedekah (HR. Bukhari 6021)",
         "Seseorang akan bersama orang yang dicintainya (HR. Bukhari 6168)"
       ]
     }
   }
   ```

3. Simpan, lalu mulai ulang Claude Code.

`"mode": "replace"` menampilkan hadis saja. Ganti ke `"append"` kalau ingin hadis bercampur dengan teks bawaan.

## Apa yang dilakukan `install.py`

- Membaca `hadis.json`, lalu mengisi **hanya** kunci `spinnerVerbs` di `settings.json`. Setting lain tidak diubah. Kalau Anda sudah punya `spinnerVerbs` sendiri, isinya diganti.
- Membuat cadangan `settings.json.backup-<waktu>` sebelum menulis.
- Berhenti tanpa mengubah apa pun kalau `settings.json` Anda bukan JSON yang valid.
- Tidak mengakses internet.

## Memperbarui

Kalau ada hadis baru atau koreksi di repo:

```bash
git pull
python3 install.py             # tambahkan --lang en kalau memakai versi Inggris
```

## Melepas

```bash
python3 install.py --uninstall
```

Atau hapus kunci `spinnerVerbs` dari `settings.json`.

## Catatan tentang isi

Kumpulan ini sengaja hanya memuat **hadis yang sabdanya pendek**, sehingga bisa tampil utuh, bukan potongan dari hadis panjang. Sanad serta kisah atau dialog yang melatarinya tidak ditampilkan, dan redaksi antar-riwayat bisa sedikit berbeda. Terjemahan Indonesia dan Inggrisnya belum ditinjau ahli dan bukan rujukan fatwa. Untuk riwayat lengkap dan konteksnya, buka sumbernya di [sunnah.com/bukhari](https://sunnah.com/bukhari) atau [sunnah.com/muslim](https://sunnah.com/muslim) dan bertanyalah kepada ahlinya. Menemukan yang keliru? [Laporkan di sini](https://github.com/haninp/claude-code-hadis/issues/new/choose).

## Lisensi

[MIT](LICENSE). Bebas dipakai, disalin, dan diubah.

---

**English:** Replaces Claude Code's loading spinner text with authentic hadiths from Sahih al-Bukhari and Sahih Muslim, in Indonesian or English. See [README.en.md](README.en.md).
