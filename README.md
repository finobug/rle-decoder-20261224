# Fastest Run-Length Decoder in Python 3.13

[![make.fun](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounties/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/finobug/rle-decoder-20261224/rank.svg)](https://make.fun/bounties/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/finobug/rle-decoder-20261224/reward.svg)](https://make.fun/bounties/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard)

Decoder run-length tercepat yang saya temukan lewat benchmark 9 distribusi sintetis
meniru hidden test: loop per-byte atas `bytes` tanpa regex, import hanya `os`.
Digit diubah sekali lewat `bytes.translate` jadi nilai biner, LF akhir jadi sentinel
yang mem-flush run terakhir, dan run pendek diambil dari tabel repeat prahitung.
Fuzz 311 kasus lawan reference byte-identik; 6 contoh kit lolos dua run.

## Cara run

```bash
python3 main.py
```

Program membaca satu-satunya file di `MAKEFUN_INPUT_DIR` (fallback `/input`) dan
menulis hasil decode + satu LF ke `MAKEFUN_OUTPUT_DIR` (fallback `/output`).

---
Dibuat untuk [make.fun](https://make.fun).
