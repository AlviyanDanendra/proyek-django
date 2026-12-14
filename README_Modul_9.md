# Modul 9 — Autentikasi dan komentar

Implementasi untuk https://github.com/Qimm99/proyek-django.git.
Branch lokal: `feature/modul-9-autentikasi`.
Dasar main saat pengerjaan: `5cd8ce8`.
Dependensi model Post: commit `a7e7e90` dari `feature/model-dan-admin`, dimasukkan secara fast-forward. Folder blog belum tersedia di main saat pengerjaan, sehingga template dan view dasar juga disediakan.

## Menjalankan paket proyek di Windows

Ekstrak ZIP, buka terminal di folder `proyek-django`:

```bat
python -m venv myenv
myenv\Scripts\activate.bat
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py check
python manage.py test
python manage.py runserver
```

Buka http://127.0.0.1:8000/. Daftar akun di `/accounts/signup/`, masuk di `/accounts/login/`, dan kelola data di `/admin/`.
Posting baru tersimpan sebagai draft. Untuk tampil di beranda, atur tanggal publikasi melalui admin ke waktu sekarang atau sebelumnya. Komentar menunggu persetujuan admin; gunakan aksi 'Setujui komentar terpilih'.

Konfigurasi bawaan masih untuk pengembangan lokal: DEBUG=True dan secret key pengembangan dari repo asal. Jangan gunakan konfigurasi ini untuk produksi.

## Memasang perubahan ke clone Git kelompok

ZIP tidak membawa folder `.git`. Gunakan clone Git asli untuk membuat branch dan PR. Jalankan dari folder clone yang bersih. Kedua patch dalam paket adalah alternatif; pilih SATU sesuai kondisi main.

Jika main masih pada `5cd8ce8` dan belum memiliki model Post:

```bat
git switch main
git pull origin main
git switch -c feature/modul-9-autentikasi
git apply --check ..\Modul_9_Dari_Main.patch
git apply ..\Modul_9_Dari_Main.patch
```

Jika model/admin pada commit `a7e7e90` sudah digabung ke main:

```bat
git switch main
git pull origin main
git switch -c feature/modul-9-autentikasi
git apply --check ..\Modul_9_Tanpa_Dependensi.patch
git apply ..\Modul_9_Tanpa_Dependensi.patch
```

Sesuaikan lokasi patch dengan tempat ekstraksinya. Jika `git apply --check` gagal, hentikan dan periksa perbedaan file; jangan menimpa pekerjaan anggota lain. Apabila main masih kosong, koordinasikan dengan ketua karena patch dari main mencakup dependensi model/admin anggota lain.

Setelah patch terpasang:

```bat
python manage.py migrate
python manage.py check
python manage.py test
git add blog mysite README_Modul_9.md
git commit -m "Implementasi Modul 9: autentikasi dan komentar"
git push -u origin feature/modul-9-autentikasi
```

Di GitHub buka repository, pilih Compare & pull request. Base: main; compare: feature/modul-9-autentikasi. Gunakan deskripsi di bagian berikut dan pilih ketua sebagai reviewer. Jangan merge sendiri. Kumpulkan link PR yang benar-benar terbentuk; jika dosen mengharuskan link repo utama, sertakan link repo dan PR.

## Draf deskripsi Pull Request

Judul: Implementasi Modul 9 — Autentikasi dan komentar

- Login bawaan Django, signup UserCreationForm, dan logout POST dengan CSRF.
- Proteksi tambah/edit melalui login_required; edit dibatasi ke penulis atau staff.
- Relasi Post–Comment dengan CASCADE dan related_name comments.
- CommentForm dan halaman input komentar; moderasi dan hitungan komentar yang disetujui.
- Konfigurasi admin dan migrasi 0002_comment.
- View/template dasar disertakan karena belum tersedia pada main saat pengerjaan.
- Signup ditambahkan untuk memenuhi tujuan pembelajaran, meskipun langkah praktik tidak menjabarkannya.

Jalankan ulang `python manage.py test` di mesin reviewer sebelum merge.

## Jawaban tugas 9.5

1. CASCADE menghapus objek anak ketika objek induk dihapus. Jika Post dihapus, seluruh Comment terkait ikut terhapus. SET_NULL mempertahankan objek anak tetapi mengosongkan referensinya ke induk. SET_NULL memerlukan null=True pada ForeignKey. Gunakan jika data anak tetap perlu disimpan walaupun induknya hilang.

2. login_required memeriksa autentikasi di server sebelum menjalankan view. Pengguna anonim yang mengakses URL secara langsung tetap dialihkan ke login. Kondisi if user.is_authenticated pada template hanya mengatur tampilan tautan; view tetap bisa diakses langsung jika tidak dilindungi. Keduanya berguna bersama: template mengatur antarmuka, view menegakkan akses. Pembatasan kepemilikan/peran tetap perlu diperiksa terpisah.
