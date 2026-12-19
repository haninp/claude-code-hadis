# Cara berkontribusi

Siapa saja boleh mengoreksi, menambah, atau mengusulkan pengganti hadis.

## Jalur termudah: buat issue

Tidak perlu bisa git. Buka [Issues → New issue](https://github.com/haninp/claude-code-hadis/issues/new/choose), pilih **Koreksi atau usul hadis**, isi formulirnya.

## Jalur pull request

1. Buka [`hadis.json`](hadis.json) di GitHub, klik ikon pensil (GitHub otomatis membuatkan fork).
2. Sunting atau tambah satu entri, dengan format:

   ```json
   {
     "teks": "Kezaliman adalah kegelapan-kegelapan pada hari kiamat",
     "en": "Oppression will be layers of darkness on the Day of Resurrection",
     "sumber": "Bukhari 2447, Muslim 2579"
   }
   ```

   `teks` adalah terjemahan Indonesia dan `en` terjemahan Inggris. Keduanya wajib diisi.

3. Klik **Propose changes**, lalu buat pull request. Di deskripsinya, sertakan tautan ke hadisnya (mis. https://sunnah.com/bukhari:2447).

Kalau bekerja di lokal, jalankan `python3 install.py --check` sebelum mengirim.

## Aturan isi

1. **Hanya hadis dari Shahih al-Bukhari dan/atau Shahih Muslim.**
2. **Nomor wajib bisa dicek.** Penomoran mengikuti sunnah.com (Bukhari: Fathul Bari; Muslim: Muhammad Fu'ad Abdul Baqi). Sertakan tautannya di pull request.
3. **Jangan sampai salah nisbat.** Sanad dan kisah pengantar tidak perlu ikut. Sebutkan rujukan terjemahan bila ada.
   - **Sabda Nabi ﷺ:** ditulis langsung. Pilih yang sabdanya memang pendek lalu terjemahkan seluruhnya; jangan mengambil satu kalimat dari sabda yang panjang.
   - **Riwayat sahabat tentang Nabi ﷺ:** tulis sebagai berita ("Nabi ﷺ melarang …"), jangan seolah ucapan beliau.
   - **Perkataan sahabat:** wajib diawali nama sahabatnya ("Mu'adz bin Jabal: …").
4. **Pendek.** Teks tampil sebagai teks loading di terminal; maksimal ±110 karakter. Kalau terjemahan utuhnya lebih panjang dari itu, pilih hadis lain.
5. **Netral.** Hindari pilihan yang dimaksudkan untuk menyerang kelompok atau mazhab tertentu.

## Adab diskusi

Perbedaan terjemahan itu wajar. Sampaikan dengan dalil atau rujukan, dan dengan baik.
