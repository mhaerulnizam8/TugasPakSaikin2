# ==========================================
#   SISTEM NILAI MAHASISWA - Menggunakan List
# ==========================================

daftar_nilai = []  # List untuk menyimpan nilai

# --- Fungsi 1: Tambah nilai ke dalam list ---
def tambah_nilai(nilai):
    # TODO: tambahkan 'nilai' ke dalam daftar_nilai
    daftar_nilai.append(nilai)

# --- Fungsi 2: Hitung rata-rata ---
def hitung_rata_rata():
    if len(daftar_nilai) == 0:
        return 0
    # TODO: hitung dan kembalikan nilai rata-rata
    total = sum(daftar_nilai)
    rata_rata = total / len(daftar_nilai)
    return rata_rata

# --- Fungsi 3: Cari nilai tertinggi ---
def cari_tertinggi():
    if len(daftar_nilai) == 0:
        return 0
    # TODO: kembalikan nilai tertinggi dari daftar_nilai
    return max(daftar_nilai)

# --- Fungsi 4: Cari nilai terendah ---
def cari_terendah():
    if len(daftar_nilai) == 0:
        return 0
    # TODO: kembalikan nilai terendah dari daftar_nilai
    return min(daftar_nilai)

# --- Fungsi 5: Tampilkan semua nilai ---
def tampilkan_nilai():
    print("\n=== Daftar Nilai Mahasiswa ===")
    # TODO: tampilkan semua nilai dengan nomor urut
    if len(daftar_nilai) == 0:
        print("Daftar nilai kosong.")
    else:
        for i, nilai in enumerate(daftar_nilai, start=1):
            print(f"{i}. {nilai}")
    
    # Tambahan: Menampilkan ringkasan statistik
    print("-" * 30)
    print(f"Rata-rata: {hitung_rata_rata():.2f}")
    print(f"Tertinggi: {cari_tertinggi()}")
    print(f"Terendah : {cari_terendah()}")

# ==========================================
#   PROGRAM UTAMA (jangan diubah)
# ==========================================
print("=== Input Nilai Mahasiswa ===")
n = int(input("Masukkan jumlah mahasiswa: "))

for i in range(n):
    nilai = float(input(f"Nilai mahasiswa ke-{i+1}: "))
    tambah_nilai(nilai)

tampilkan_nilai()

print("\nMuhamad Haerul Nizam")
print("TI22250026")
