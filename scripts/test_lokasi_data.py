"""
Uji untuk lokasi_data.py. Jalankan:  python -m pytest scripts/test_lokasi_data.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from lokasi_data import mentah, olahan


def test_setiap_tarikan_punya_folder_mentah_dan_olahan_bertanggal():
    assert mentah("proyek", "2026-10-12") == os.path.join("proyek", "data", "tarikan_2026-10-12", "mentah")
    assert olahan("proyek", "2026-10-12") == os.path.join("proyek", "data", "tarikan_2026-10-12", "olahan")
