"""
Uji untuk tarik_rs.py (hanya logika murni, tanpa akses jaringan). Jalankan:
    python -m pytest scripts/test_tarik_rs.py
(Jangan jalankan pytest tanpa nama berkas: test_scraper.py memanggil situs SIRS sungguhan.)
"""

import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from tarik_rs import kode_belum_ada, kode_sudah_diambil, profil_valid, tambah_csv


# ── kode_belum_ada ─────────────────────────────────────────────────────────────
def test_kode_belum_ada_hanya_yang_ada_di_sirs_tapi_tidak_di_data():
    assert kode_belum_ada(["1111111", "2222222", "3333333"], ["1111111", "3333333"]) == ["2222222"]


def test_kode_belum_ada_menyamakan_nol_di_depan_dan_spasi():
    assert kode_belum_ada([" 123456 ", "7654321"], ["0123456"]) == ["7654321"]


def test_kode_belum_ada_unik_dan_terurut():
    assert kode_belum_ada(["3000000", "1000000", "3000000", "2000000"], []) == ["1000000", "2000000", "3000000"]


def test_kode_belum_ada_kosong_bila_semua_sudah_ada():
    assert kode_belum_ada(["1111111"], ["1111111", "2222222"]) == []


# ── profil_valid ───────────────────────────────────────────────────────────────
def test_profil_valid_bila_nama_rs_terisi():
    assert profil_valid({"kode_rs": "1", "nama_rs": "RS Contoh"})


def test_profil_tidak_valid_bila_nama_rs_kosong_atau_tidak_ada():
    assert not profil_valid({"kode_rs": "1", "nama_rs": "   "})
    assert not profil_valid({"kode_rs": "1"})


# ── kode_sudah_diambil (dasar untuk melanjutkan tarikan yang terputus) ─────────
def test_kode_sudah_diambil_membaca_kode_dari_profil_yang_sudah_tersimpan(tmp_path):
    pd.DataFrame({"kode_rs": ["123456", "7654321"], "nama_rs": ["A", "B"]}).to_csv(
        tmp_path / "data_profil_rs.csv", index=False, encoding="utf-8-sig")
    assert sorted(kode_sudah_diambil(str(tmp_path))) == ["0123456", "7654321"]


def test_kode_sudah_diambil_kosong_bila_belum_ada_berkas(tmp_path):
    assert kode_sudah_diambil(str(tmp_path)) == []


# ── tambah_csv ─────────────────────────────────────────────────────────────────
def test_tambah_csv_menulis_header_sekali_dan_menambah_baris_berikutnya(tmp_path):
    path = str(tmp_path / "x.csv")
    tambah_csv(path, [{"kode_rs": "1", "nilai": 5}], ["kode_rs", "nilai"])
    tambah_csv(path, [{"kode_rs": "2", "nilai": 7}], ["kode_rs", "nilai"])
    mentah = open(path, "rb").read()
    assert mentah.count(b"\xef\xbb\xbf") == 1          # BOM hanya di awal berkas
    assert mentah.count(b"kode_rs,nilai") == 1          # header hanya sekali
    hasil = pd.read_csv(path, dtype=str)
    assert hasil["kode_rs"].tolist() == ["1", "2"]


def test_tambah_csv_tidak_membuat_berkas_bila_tidak_ada_baris(tmp_path):
    path = str(tmp_path / "kosong.csv")
    tambah_csv(path, [], ["kode_rs"])
    assert not os.path.exists(path)
