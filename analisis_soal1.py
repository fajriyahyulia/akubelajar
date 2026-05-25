# ============================================================
# TUGAS ANGGOTA 2 - SOAL NO. 1
# Apakah kode sudah memenuhi semua prinsip SOLID?
# ============================================================

"""
JAWABAN SOAL NO. 1
Kode program di atas BELUM memenuhi semua prinsip SOLID.

Penjelasan singkat per prinsip:

1. SRP (Single Responsibility Principle)
   - Class Hewan memiliki method makan() DAN terbang() sekaligus.
   - Tidak semua hewan bisa terbang (contoh: sapi, ikan, gajah).
   - Artinya class Hewan menanggung tanggung jawab yang TIDAK seharusnya dia miliki.
   - BELUM TERPENUHI.

2. OCP (Open/Closed Principle)
   - Method rawat_semua_hewan() di class KebunBinatang memanggil terbang() secara langsung.
   - Kalau ada jenis hewan baru yang tidak bisa terbang, kita HARUS ubah kode lama.
   - Harusnya kode terbuka untuk ditambah, tapi tertutup untuk diubah.
   - BELUM TERPENUHI.

3. LSP (Liskov Substitution Principle)
   - Jika kita buat subclass seperti Ikan atau Sapi yang extends Hewan,
     mereka tetap "dipaksa" punya method terbang().
   - Subclass tidak bisa menggantikan superclass dengan benar karena
     perilakunya tidak masuk akal (ikan terbang?).
   - BELUM TERPENUHI.

4. ISP (Interface Segregation Principle)
   - Semua hewan dipaksa punya kemampuan terbang lewat method terbang().
   - Hewan yang tidak bisa terbang terpaksa "membawa" method yang tidak relevan.
   - Interface (atau class) terlalu gemuk, tidak terpecah sesuai kebutuhan.
   - BELUM TERPENUHI.

5. DIP (Dependency Inversion Principle)
   - Class KebunBinatang langsung bergantung pada class Kandang secara konkret.
   - Tidak menggunakan abstraksi/interface.
   - Perubahan pada Kandang bisa langsung mempengaruhi KebunBinatang.
   - BELUM TERPENUHI.

KESIMPULAN:
Kode di atas TIDAK memenuhi satupun prinsip SOLID secara penuh.
Semua 5 prinsip perlu diperbaiki.
"""

# Demonstrasi masalah di kode awal
print("=== DEMONSTRASI MASALAH KODE AWAL ===")

class Hewan:
    def __init__(self, nama, jenis):
        self.nama = nama
        self.jenis = jenis

    def makan(self):
        print(f"{self.nama} sedang makan.")

    def terbang(self):
        # MASALAH: Sapi tidak bisa terbang! Tapi method ini tetap ada
        print(f"{self.nama} sedang terbang.")  # Ini tidak masuk akal untuk sapi/ikan


# Contoh masalah nyata
sapi = Hewan("Budi", "Sapi")
sapi.makan()    # OK, masuk akal
sapi.terbang()  # ANEH! Sapi kok terbang?

ikan = Hewan("Nemo", "Ikan")
ikan.terbang()  # SANGAT ANEH! Ikan tidak bisa terbang
