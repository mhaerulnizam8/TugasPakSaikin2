belanjaan = {
    "senin": [
        ("beras", 5, 12000),
        ("gula", 10, 2000),
        ("minyak", 3, 15000),
    ],
    "selasa": [
        ("sie", 2, 12000),
        ("telo", 10, 2000),
        ("kupi", 2, 10000),
    ],
    "rabu": [
        ("gula", 1, 85000),
        ("mie", 2, 5000),
        ("rokok", 1, 2000),
    ]
}

def hitung_total_hari(data_hari):
    total = 0
    for nama, jumlah, harga in data_hari:
        total += jumlah * harga
    return total

def rekap_semua_barang(data):
    rekap = {}
    for hari in data:
        for nama, jumlah, harga in data[hari]:
            if nama not in rekap:
                rekap[nama] = {"jumlah": 0, "total_harga": 0}
            rekap[nama]["jumlah"] += jumlah
            rekap[nama]["total_harga"] += jumlah * harga
    return rekap

def cari_barang(data, keyword):
    hasil = []
    for hari in data:
        for nama, jumlah, harga in data[hari]:
            if keyword.lower() in nama.lower():
                hasil.append((hari, nama, jumlah, harga))
    return hasil

def urutkan_barang_terbanyak(rekap):
    return sorted(rekap.items(), key=lambda x: x[1]["jumlah"], reverse=True)

# TAMPILKAN DATA
print("DATA BELANJA")
for hari, items in belanjaan.items():
    print(f"\nHari: {hari}")
    for nama, jumlah, harga in items:
        print(f"- {nama} | jumlah: {jumlah} | harga: {harga}")

# TOTAL PER HARI
print("\nTOTAL PER HARI")
for hari in belanjaan:
    total = hitung_total_hari(belanjaan[hari])
    print(f"{hari}: Rp{total}")

# TOTAL SEMUA
total_semua = sum(hitung_total_hari(belanjaan[h]) for h in belanjaan)
print(f"\nTotal semua belanja: Rp{total_semua}")

# REKAP
rekap = rekap_semua_barang(belanjaan)
print("\nREKAP SEMUA BARANG")
for nama, info in rekap.items():
    print(f"{nama} -> jumlah {info['jumlah']}, total: Rp{info['total_harga']}")

# BARANG TERBANYAK
print("\nBARANG TERBANYAK")
terbanyak = urutkan_barang_terbanyak(rekap)
for nama, info in terbanyak:
    print(f"{nama} ({info['jumlah']} pcs)")

# PENCARIAN
keyword = input("\nMasukkan nama barang yang ingin dicari: ")
hasil = cari_barang(belanjaan, keyword)

print("HASIL PENCARIAN")
if hasil:
    for hari, nama, jumlah, harga in hasil:
        print(f"{hari} -> {nama} | jumlah: {jumlah} | harga: {harga}")
else:
    print("Barang tidak ditemukan")

# DISKON
if total_semua > 10000:
    diskon = total_semua * 0.1
    total_akhir = total_semua - diskon
    print(f"\nAnda mendapat diskon 10%: Rp{diskon}")
    print(f"Total setelah diskon: Rp{total_akhir}")
else:
    print("\nTidak ada diskon")
