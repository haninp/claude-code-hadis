# Cara berkontribusi

Siapa saja boleh mengoreksi, menambah, atau mengusulkan pengganti hadis.

## Jalur termudah: buat issue

Tidak perlu bisa git. Buka [Issues → New issue](https://github.com/haninp/claude-code-hadis/issues/new/choose), pilih **Koreksi atau usul hadis**, isi formulirnya.

## Jalur pull request

1. Buka [`hadis.json`](hadis.json) di GitHub, klik ikon pensil (GitHub otomatis membuatkan fork).
2. Sunting atau tambah satu entri, dengan format:

   ```json
   {
     "teks": "Permudahlah dan jangan mempersulit",
     "sumber": "Bukhari 69, Muslim 1734"
   }
   ```

3. Klik **Propose changes**, lalu buat pull request. Di deskripsinya, sertakan tautan ke hadisnya (mis. https://sunnah.com/bukhari:69).

Kalau bekerja di lokal, jalankan `python3 install.py --check` sebelum mengirim.

## Aturan isi

1. **Hanya hadis dari Shahih al-Bukhari dan/atau Shahih Muslim.**
2. **Nomor wajib bisa dicek.** Penomoran mengikuti sunnah.com (Bukhari: Fathul Bari; Muslim: Muhammad Fu'ad Abdul Baqi). Sertakan tautannya di pull request.
3. **Terjemahan setia pada makna.** Boleh ringkas atau mengambil satu potongan, asal potongan itu tidak mengubah maksud hadisnya. Sebutkan rujukan terjemahan bila ada.
4. **Pendek.** Teks tampil di satu baris terminal; usahakan di bawah ±90 karakter.
5. **Netral.** Hindari pilihan yang dimaksudkan untuk menyerang kelompok atau mazhab tertentu.

## Adab diskusi

Perbedaan terjemahan itu wajar. Sampaikan dengan dalil atau rujukan, dan dengan baik.
