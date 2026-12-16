LIST STRING METHODS DI PYTHON
=========================================
1. UBAH HURUF (CASE)
--------------------
- .capitalize()   : Mengubah huruf pertama menjadi kapital, sisanya huruf kecil.
- .casefold()     : Mengubah string menjadi huruf kecil secara agresif (cocok untuk perbandingan teks lintas bahasa).
- .lower()        : Mengubah seluruh karakter menjadi huruf kecil.
- .swapcase()     : Membalik huruf besar menjadi kecil, dan huruf kecil menjadi besar.
- .title()        : Mengubah huruf pertama pada setiap kata menjadi kapital.
- .upper()        : Mengubah seluruh karakter menjadi huruf besar.

---------------------------------------
2. BERSIHKAN & RAPIKAN (TRIM & PADDING)
---------------------------------------
- .center(width, fillchar) : Menengahkan string dengan lebar tertentu menggunakan karakter pengisi (default spasi).
- .expandtabs(tabsize)     : Mengganti karakter tab (\t) dengan spasi sejumlah tabsize (default 8).
- .ljust(width, fillchar)  : Meratakan string ke kiri dengan lebar tertentu.
- .lstrip(chars)           : Menghapus spasi atau karakter tertentu di sebelah kiri (awal) string.
- .rjust(width, fillchar)  : Meratakan string ke kanan dengan lebar tertentu.
- .rstrip(chars)           : Menghapus spasi atau karakter tertentu di sebelah kanan (akhir) string.
- .strip(chars)            : Menghapus spasi atau karakter tertentu di kedua ujung (kiri & kanan) string.
- .zfill(width)            : Menambahkan angka nol ('0') di depan string hingga mencapai panjang width.

----------------
3. CARI & HITUNG
----------------
- .count(sub, start, end)       : Menghitung jumlah kemunculan substring di dalam string.
- .endswith(suffix, start, end) : Mengembalikan True jika string diakhiri dengan suffix tertentu.
- .find(sub, start, end)        : Mencari indeks pertama kemunculan substring; mengembalikan -1 jika tidak ditemukan.
- .index(sub, start, end)       : Sama seperti .find(), tetapi memunculkan ValueError jika tidak ditemukan.
- .rfind(sub, start, end)       : Mencari indeks terakhir kemunculan substring; mengembalikan -1 jika tidak ditemukan.
- .rindex(sub, start, end)      : Sama seperti .rfind(), tetapi memunculkan ValueError jika tidak ditemukan.
- .startswith(prefix, start, end) : Mengembalikan True jika string diawali dengan prefix tertentu.

-------------------------
4. GANTI, PECAH, & GABUNG
-------------------------
- .join(iterable)             : Menggabungkan elemen iterable (seperti list/tuple) menjadi satu string menggunakan string pemanggil sebagai pemisah.
- .partition(sep)             : Memecah string pada kemunculan pertama sep menjadi tuple 3 elemen: (sebelum, sep, sesudah).
- .removeprefix(prefix)       : Menghapus awalan prefix jika ada, jika tidak mengembalikan salinan string asli.
- .removesuffix(suffix)       : Menghapus akhiran suffix jika ada, jika tidak mengembalikan salinan string asli.
- .replace(old, new, count)   : Mengganti kemunculan substring old dengan new sebanyak count (default semua).
- .rpartition(sep)            : Memecah string pada kemunculan terakhir sep menjadi tuple 3 elemen: (sebelum, sep, sesudah).
- .rsplit(sep, maxsplit)      : Memecah string menjadi list dari sebelah kanan berdasarkan pemisah sep.
- .split(sep, maxsplit)       : Memecah string menjadi list dari sebelah kiri berdasarkan pemisah sep.
- .splitlines(keepends)       : Memecah string berdasarkan baris baru (\n, \r\n) menjadi list.

------------------------------------------------
5. CEK ISI (MENGHASILKAN BOOLEAN: True / False) (CASTING STRING)
------------------------------------------------
- .isalnum()      : True jika semua karakter adalah alfanumerik (huruf atau angka) dan tidak kosong.
- .isalpha()      : True jika semua karakter adalah huruf alfabet dan tidak kosong.
- .isascii()      : True jika semua karakter adalah karakter ASCII (atau string kosong).
- .isdecimal()    : True jika semua karakter adalah angka desimal (0-9) dan tidak kosong.
- .isdigit()      : True jika semua karakter adalah digit (termasuk pangkat seperti '²') dan tidak kosong.
- .isidentifier() : True jika string merupakan nama identifier/variabel yang valid di Python.
- .islower()      : True jika semua karakter huruf adalah huruf kecil.
- .isnumeric()    : True jika semua karakter adalah numerik (termasuk pecahan Unicode seperti '½') dan tidak kosong.
- .isprintable()  : True jika semua karakter dapat dicetak (bukan karakter kontrol seperti \n).
- .isspace()      : True jika semua karakter adalah whitespace (spasi, tab, newline) dan tidak kosong.
- .istitle()      : True jika string mengikuti aturan kapitalisasi judul (Title Case).
- .isupper()      : True jika semua karakter huruf adalah huruf besar.

PENJELASAN PARAMETER (ISI DI DALAM KURUNG)
=====================================================
Isi di dalam tanda kurung disebut parameter (atau argumen saat dipanggil), yaitu nilai masukan tambahan untuk mengatur cara kerja metode tersebut.

--------------------------------------
1. PENGATURAN LEBAR & KARAKTER PENGISI
--------------------------------------
- width (int)               : Target total panjang karakter yang diinginkan setelah string dirapikan (misalnya 10).
- fillchar (str, 1 karakter): Karakter pengisi untuk menutupi ruang kosong hingga mencapai width (default: spasi " ").
- tabsize (int)             : Jumlah spasi untuk menggantikan satu karakter tab \t (default: 8).
- chars (str)               : Kumpulan karakter yang ingin dihapus di ujung string (default: semua whitespace seperti spasi, tab, newline).

---------------------------
2. PENCARIAN & BATAS POSISI
---------------------------
- sub (str)                 : Potongan teks (substring) yang ingin dicari atau dihitung kemunculannya.
- prefix / suffix (str/tuple): Teks awalan (prefix) atau akhiran (suffix) yang dicek atau dihapus. Bisa diisi satu string atau tuple, misalnya (".jpg", ".png").
- start (int, opsional)     : Indeks posisi awal mulai pencarian.
- end (int, opsional)       : Indeks posisi akhir batas pencarian.

-------------------------------
3. PENGGANTIAN & PEMECAHAN TEKS
-------------------------------
- old (str)                 : Teks lama yang ingin diganti.
- new (str)                 : Teks baru sebagai pengganti.
- count (int, opsional)     : Batas maksimal berapa kali penggantian dilakukan (default: mengganti semua yang ditemukan).
- sep (str)                 : Karakter atau teks pemisah (separator) untuk memotong string. Pada .split(), jika dikosongkan otomatis memotong berdasarkan spasi berlebih.
- maxsplit (int, opsional)  : Batas maksimal berapa kali string boleh dipecah (default: -1, artinya pecah semua).
- keepends (bool)           : Jika True, karakter baris baru (\n) di akhir tiap potongan tetap dipertahankan (default: False).
- iterable (list/tuple/dll) : Kumpulan data berisi string yang akan digabungkan menjadi satu teks utuh.