class Policy:
    """Cetakan polis asuransi untuk peserta Doraemon Insurance."""

    def __init__(self, nama, usia, uang_pertanggungan):
        self.nama = nama
        self.usia = usia
        self.uang_pertanggungan = uang_pertanggungan

    def hitung_premi(self):
        premi = 0.02 * self.uang_pertanggungan
        if self.usia > 50:
            premi = premi * 1.30
        return premi


class Claim:
    """Merepresentasikan klaim asuransi yang dapat dijumlahkan dengan operator +."""

    def __init__(self, jumlah, keterangan="Klaim"):
        self.jumlah = jumlah
        self.keterangan = keterangan

    def __add__(self, other):
        if isinstance(other, Claim):
            return Claim(self.jumlah + other.jumlah, "Total Klaim")
        if isinstance(other, (int, float)):
            return Claim(self.jumlah + other, "Total Klaim")
        return NotImplemented

    def __str__(self):
        return f"Rp{self.jumlah:,.0f}"
