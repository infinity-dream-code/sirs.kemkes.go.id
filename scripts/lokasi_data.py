"""
Lokasi data per tanggal tarikan SIRS:

data/tarikan_<tanggal>/mentah/   hasil scraping apa adanya
data/tarikan_<tanggal>/olahan/   fitur lebar dan data bersih dari tarikan itu

Tarikan lama (7 Mei 2026) tetap di data/raw dan data/ml.
"""

import os


def mentah(base_dir, tanggal) -> str:
    return os.path.join(base_dir, "data", f"tarikan_{tanggal}", "mentah")


def olahan(base_dir, tanggal) -> str:
    return os.path.join(base_dir, "data", f"tarikan_{tanggal}", "olahan")
