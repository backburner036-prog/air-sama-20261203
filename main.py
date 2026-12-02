"""Apakah semua air sama? — make.fun entry.

Setup: semua air dipanggil dengan satu kata yang sama, "air", seolah
satu kata berarti satu benda yang sama. Punchline: yang sama ternyata
cuma namanya — sumur melayani badan, galon melayani tenggorokan, air
mata melayani hati; tiga air, tiga tugas, tiga nasib.

    "Tidak: sumur buat badan, galon buat tenggorokan, air mata buat
    hati — yang sama cuma namanya, air."

Tiga beat: jawaban tegas "Tidak" di awal, triplet konkret khas
Indonesia (sumur, galon, air mata) di tengah, lalu twist di kata-kata
terakhir yang menjawab langsung pertanyaan bounty: sama? Tidak — yang
sama cuma namanya. Tripletnya sengaja naik dari badan ke tenggorokan
ke hati — dari yang paling fisik ke yang paling batin — supaya baris
ini terasa seperti tangga, bukan sekadar daftar.
"""

TEXT = "Tidak: sumur buat badan, galon buat tenggorokan, air mata buat hati — yang sama cuma namanya, air."

# Batas bounty: SATU baris, tanpa batas karakter eksplisit; tie-break
# juri memakai bytes (lebih pendek lebih baik). TEXT 98 karakter /
# 100 bytes UTF-8 — jauh di bawah target aman 160 karakter.
MAX_LEN = 160


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan panjang teks dalam batas bounty (1-160 karakter)."""
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    assert "\n" not in text, "entri harus satu baris"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    save_line(TEXT)
    back = open("/output/entry.txt", encoding="utf-8").read()
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(f"OK: {n} karakter -> /output/entry.txt")


if __name__ == "__main__":
    main()
