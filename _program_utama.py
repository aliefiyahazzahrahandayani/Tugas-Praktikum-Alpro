from doraemon_insurance import Policy, Claim

# Membuat dua instance Policy: Nobita dan Shizuka
polis_nobita = Policy("Nobita", 10, 50_000_000)
polis_shizuka = Policy("Shizuka", 55, 50_000_000)

print("=== Daftar Polis Doraemon Insurance ===")
for polis in (polis_nobita, polis_shizuka):
    premi = polis.hitung_premi()
    print(
        f"Nama: {polis.nama} | Usia: {polis.usia} tahun | "
        f"UP: Rp{polis.uang_pertanggungan:,.0f} | Premi: Rp{premi:,.0f}"
    )

# Membuat beberapa instance Claim dan menjumlahkannya dengan operator +
klaim_1 = Claim(1_500_000, "Perbaikan kacamata")
klaim_2 = Claim(2_250_000, "Biaya klinik")
klaim_3 = Claim(750_000, "Perbaikan sepeda")

total_klaim = klaim_1 + klaim_2 + klaim_3

print("\n=== Rekap Klaim ===")
print(f"{klaim_1.keterangan}: {klaim_1}")
print(f"{klaim_2.keterangan}: {klaim_2}")
print(f"{klaim_3.keterangan}: {klaim_3}")
print(f"Total Klaim: {total_klaim}")
