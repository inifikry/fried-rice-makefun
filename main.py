#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe.

Writes one complete fried rice recipe (miso-butter fried rice with a
crispy egg lace) to /output/entry.txt.

Deterministic: the same bytes are written on every run.
"""

import os

RECIPE = """NASGOR MENTEGA MISO & TELUR RENDA

SAUS: 1 sdm miso, 1 sdm kecap manis, 1 sdt kecap asin, 1 sdt saus tiram, 1 sdt minyak wijen, 1/2 sdt gula.
ISI: 400 g nasi dingin, 150 g ayam cincang, 2 telur, 3 bawang putih, 3 bawang merah, 2 daun bawang, 100 g jagung, 1 sdt cabai.

1. Panaskan wajan api besar 1 menit sampai berasap, lelehkan 1 sdm mentega + 1 sdm minyak, tumis bawang 30 detik.
2. Masak ayam 2 menit sampai cokelat, geser ke pinggir.
3. Tuang telur kocok tipis-tipis jadi jaring, goreng 30 detik sampai renyah; angkat.
4. Tambah 1 sdm mentega, masukkan nasi; tekan, diamkan 2 menit sampai berdesis dan berkerak.
5. Tuang saus, aduk 1 menit. Masukkan jagung, telur, daun bawang, cabai; aduk 30 detik. Taburi bawang goreng.

VARIASI: (1) Ayam ganti udang + nanas panggang. (2) Pedas: 1 sdm sambal + jeruk nipis.
TIPS: (1) Nasi dingin semalam, bukan nasi baru. (2) Wajan berasap dulu sebelum minyak masuk: itu aroma smoky. (3) Jangan aduk terus; biarkan berkerak, jangan tambah air/saus."""

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
