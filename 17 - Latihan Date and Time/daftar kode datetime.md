# Referensi Format `datetime` Python (`strftime` / `f-string`)

Contoh objek acuan:
```python
import datetime
sekarang = datetime.datetime(2026, 12, 17, 13, 42, 9)
```

---

## 1. Format Hari

| Kode | Keterangan | Contoh Output |
| :--- | :--- | :--- |
| `%A` | Nama hari lengkap | `Thursday` |
| `%a` | Nama hari singkat | `Thu` |
| `%w` | Angka hari (`0` = Minggu, `6` = Sabtu) | `4` |
| `%j` | Hari ke- dalam setahun (`001` – `366`) | `351` |

---

## 2. Format Tanggal & Bulan

| Kode | Keterangan | Contoh Output |
| :--- | :--- | :--- |
| `%d` | Tanggal 2 digit (`01` – `31`) | `17` |
| `%B` | Nama bulan lengkap | `December` |
| `%b` | Nama bulan singkat | `Dec` |
| `%m` | Bulan dalam angka (`01` – `12`) | `12` |
| `%Y` | Tahun 4 digit | `2026` |
| `%y` | Tahun 2 digit | `26` |

---

## 3. Format Waktu (Jam)

| Kode | Keterangan | Contoh Output |
| :--- | :--- | :--- |
| `%H` | Jam format 24 jam (`00` – `23`) | `13` |
| `%I` | Jam format 12 jam (`01` – `12`) | `01` |
| `%p` | Penanda `AM` atau `PM` | `PM` |
| `%M` | Menit (`00` – `59`) | `42` |
| `%S` | Detik (`00` – `59`) | `09` |
| `%f` | Mikrodetik (`000000` – `999999`) | `000000` |

---

## 4. Minggu & Zona Waktu

| Kode | Keterangan | Contoh Output |
| :--- | :--- | :--- |
| `%U` | Minggu ke- dalam tahun (awal Minggu, `00` – `53`) | `50` |
| `%W` | Minggu ke- dalam tahun (awal Senin, `00` – `53`) | `50` |
| `%Z` | Nama zona waktu | `WITA` / `UTC` |
| `%z` | Offset terhadap UTC | `+0800` |

---

## 5. Gabungan Praktis

| Kode | Keterangan | Contoh Output |
| :--- | :--- | :--- |
| `%c` | Tanggal & waktu lokal lengkap | `Thu Dec 17 13:42:09 2026` |
| `%x` | Tanggal lokal singkat | `12/17/26` |
| `%X` | Waktu lokal lengkap | `13:42:09` |

---

## Contoh Penggunaan di Python

```python
import datetime

hari_ini = datetime.date.today()
print(f"Hari ini: {hari_ini:%A, %d %B %Y}")
```
