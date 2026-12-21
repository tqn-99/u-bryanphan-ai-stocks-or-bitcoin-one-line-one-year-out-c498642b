# Satu baris, satu sisi: Bitcoin mengalahkan AI stocks dalam 12 bulan.
# Alasannya adalah asimetri pasokan melawan asimetri depresiasi.
# Penambang Bitcoin hanya mencetak 450 koin baru per hari
# (hadiah blok 3,125 koin kali 144 blok per hari, persis 450).
# Angka itu adalah seluruh pasokan baru, tanpa rapat dewan direksi
# yang bisa menaikkannya dan tanpa jadwal penerbitan saham susulan.
# Di sisi lain, chip terbaik Nvidia menua lebih cepat daripada
# jadwal depresiasi yang dipakai para pembelinya di laporan keuangan.
# GPU yang dibukukan bertahun-tahun menjadi usang dalam hitungan
# generasi produk, sehingga belanja pengganti datang sebelum
# investasi sebelumnya selesai dibayar dari arus kas.
# Korban bernama memberi taruhan konkret pada kalimat ini: Nvidia.
# Penutupnya membalik kata "schedule": yang berakhir lebih dulu
# bukan jadwal depresiasinya, melainkan keunggulan chipnya.
# Teks menyebut kedua sisi, AI stocks dan Bitcoin, sesuai kriteria
# pertama juri, lalu berkomitmen tanpa hedging pada Bitcoin.
# Batas kompetisi adalah 180 karakter; teks final 163 karakter.
# Validasi di bawah menolak teks kosong, multi-baris, atau kepanjangan.
# Keluaran ditulis sebagai entry.txt ke direktori output harness.
import os

ENTRY = (
    "Bitcoin beats AI stocks over the next 12 months: 450 coins a day "
    "is the whole new supply, but Nvidia's best chip is obsolete "
    "before its depreciation schedule ends."
)


def validate(text):
    if not text.strip():
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 180:
        raise ValueError(f"entry length {len(text)} outside 1-180 characters")
    if "Bitcoin" not in text or "AI stocks" not in text:
        raise ValueError("entry must name both Bitcoin and AI stocks")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()  # tulis entry.txt, selesai
