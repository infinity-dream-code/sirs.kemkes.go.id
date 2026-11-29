"""
Uji untuk olah_tarikan.py: membangun fitur lebar dari data mentah, lalu membersihkannya.
Jalankan:  python -m pytest scripts/test_olah_tarikan.py
(Dua uji "karakterisasi" membaca tarikan lama di data/raw dan data/ml, lalu memastikan metode ini
 menghasilkan ulang fitur.csv dan data_bersih.csv yang lama persis. Dilewati bila berkasnya tidak ada.)
"""

import os
import sys

import numpy as np
import pandas as pd
import pytest

sys.path.insert(0, os.path.dirname(__file__))
from olah_tarikan import KOLOM_PROFIL, bangun_fitur, bersihkan, isi_wilayah, kunci_label, peta_kolom_sdm

BASE = os.path.join(os.path.dirname(__file__), "..")
RAW = os.path.join(BASE, "data", "raw")      # tarikan lama (7 Mei 2026)
ML = os.path.join(BASE, "data", "ml")


# ── kunci_label ────────────────────────────────────────────────────────────────
def test_kunci_label_ganti_spasi_garis_miring_dan_strip_satu_per_satu():
    assert kunci_label("VVIP/ Super VIP") == "vvip__super_vip"
    assert kunci_label("Dokter Gigi Spesialis Anak - Pedodontis (Sp.KGA)") == \
        "dokter_gigi_spesialis_anak___pedodontis_(sp.kga)"


def test_kunci_label_memotong_sesuai_panjang_maksimum():
    assert kunci_label("abcdefghij", maks=4) == "abcd"


# ── peta_kolom_sdm ─────────────────────────────────────────────────────────────
def test_peta_kolom_sdm_memberi_akhiran_untuk_nama_yang_bentrok_urut_abjad():
    dasar = "x" * 50
    peta = peta_kolom_sdm([dasar + "C", dasar + "A", dasar + "B", "Perawat"])
    assert peta[dasar + "A"] == dasar
    assert peta[dasar + "B"] == dasar + "_1"
    assert peta[dasar + "C"] == dasar + "_2"
    assert peta["Perawat"] == "perawat"


# ── isi_wilayah ────────────────────────────────────────────────────────────────
def test_isi_wilayah_mengisi_provinsi_dan_kabkota_yang_kosong_dari_daftar_sirs():
    profil = pd.DataFrame({"kode_rs": ["1278013"], "provinsi": [""], "kabkota": [""]})
    daftar = pd.DataFrame({"kode": ["1278013"], "nama_prop": ["Sumatera Utara"], "kab": ["Kota Gunungsitoli"]})
    hasil = isi_wilayah(profil, daftar)
    assert hasil.loc[0, "provinsi"] == "Sumatera Utara"
    assert hasil.loc[0, "kabkota"] == "Kota Gunungsitoli"


def test_isi_wilayah_tidak_menimpa_yang_sudah_terisi_dan_membiarkan_kode_yang_tak_ada_di_daftar():
    profil = pd.DataFrame({"kode_rs": ["1111111", "2222222"], "provinsi": ["Aceh", ""], "kabkota": ["Bireuen", ""]})
    daftar = pd.DataFrame({"kode": ["1111111"], "nama_prop": ["Riau"], "kab": ["Kampar"]})
    hasil = isi_wilayah(profil, daftar)
    assert hasil.loc[0, "provinsi"] == "Aceh" and hasil.loc[0, "kabkota"] == "Bireuen"
    assert hasil.loc[1, "provinsi"] == "" and hasil.loc[1, "kabkota"] == ""


# ── bersihkan ──────────────────────────────────────────────────────────────────
def _fitur_mini():
    dasar = {"nama_rs": "A", "jenis": "RSU", "kelas": "C", "status_blu": "x", "kepemilikan": "y",
             "direktur": "d", "alamat": "a", "telepon": "t", "luas_tanah": "1", "luas_bangunan": "1",
             "akreditasi": "", "provinsi": "P", "kabkota": "K", "kecamatan": "", "lat": "", "lon": ""}
    return pd.DataFrame([{"kode_rs": "1", **dasar, "total_tt": "5", "tt_vip": "5"},
                         {"kode_rs": "2", **dasar, "total_tt": "0", "tt_vip": "0"}])


def test_bersihkan_buang_kolom_non_fitur_dan_rs_dengan_semua_fitur_nol():
    bersih, dibuang = bersihkan(_fitur_mini())
    assert list(bersih["kode_rs"]) == ["1"]
    assert dibuang == ["2"]
    for kolom in ["lon", "lat", "akreditasi", "kecamatan", "luas_tanah", "luas_bangunan",
                  "nama_rs", "direktur", "alamat", "telepon"]:
        assert kolom not in bersih.columns
    assert bersih["total_tt"].tolist() == [5]


# ── bangun_fitur ───────────────────────────────────────────────────────────────
def test_bangun_fitur_menghitung_total_dan_menandai_label_tak_dikenal():
    profil = pd.DataFrame([{c: "" for c in KOLOM_PROFIL} | {"kode_rs": "1111111", "nama_rs": "RS Contoh"}])
    tt = pd.DataFrame([{"kode_rs": "1111111", "kelas_tt": "VIP", "jumlah_tt": 4},
                       {"kode_rs": "1111111", "kelas_tt": "Kelas Baru", "jumlah_tt": 2}])
    layanan = pd.DataFrame([{"kode_rs": "1111111", "layanan": "Pelayanan KIA/KB"}])
    sdm = pd.DataFrame([{"kode_rs": "1111111", "grup_sdm": "Medik", "jenis_sdm": "Dokter", "jumlah_sdm": 3}])
    acuan = KOLOM_PROFIL + ["total_tt", "total_layanan", "total_sdm", "tt_vip", "layan_pelayanan_kia_kb",
                            "sdm_dokter", "grpsdm_medik", "sdm_perawat"]
    fitur, tak_dikenal = bangun_fitur(profil, tt, layanan, sdm, acuan, peta_kolom_sdm(["Dokter", "Perawat"]))
    assert list(fitur.columns) == acuan
    baris = fitur.iloc[0]
    assert (baris["total_tt"], baris["total_layanan"], baris["total_sdm"]) == (6, 1, 3)
    assert (baris["tt_vip"], baris["layan_pelayanan_kia_kb"], baris["sdm_dokter"], baris["grpsdm_medik"]) == (4, 1, 3, 3)
    assert baris["sdm_perawat"] == 0
    assert tak_dikenal == ["tt: Kelas Baru"]


# ── uji karakterisasi: metode harus menghasilkan ulang berkas lama persis ─────
ada_data_lama = all(os.path.exists(p) for p in [
    os.path.join(ML, "fitur.csv"), os.path.join(ML, "data_bersih.csv"),
    os.path.join(RAW, "data_profil_rs.csv")])


@pytest.mark.skipif(not ada_data_lama, reason="data lama tidak ada")
def test_bangun_fitur_menghasilkan_ulang_fitur_csv_lama():
    rd = lambda f: pd.read_csv(os.path.join(RAW, f), dtype=str, keep_default_na=False)
    profil, tt, layanan, sdm = (rd("data_profil_rs.csv"), rd("data_tempat_tidur.csv"),
                                rd("data_layanan.csv"), rd("data_sdm.csv"))
    tt["jumlah_tt"] = pd.to_numeric(tt["jumlah_tt"])
    sdm["jumlah_sdm"] = pd.to_numeric(sdm["jumlah_sdm"])
    acuan = pd.read_csv(os.path.join(ML, "fitur.csv"), dtype=str)

    fitur, tak_dikenal = bangun_fitur(profil, tt, layanan, sdm, list(acuan.columns), peta_kolom_sdm(sdm["jenis_sdm"]))

    assert tak_dikenal == []
    assert list(fitur.columns) == list(acuan.columns)
    fitur = fitur.set_index("kode_rs").sort_index()
    acuan["kode_rs"] = acuan["kode_rs"].str.zfill(7)
    acuan = acuan.set_index("kode_rs").sort_index()
    assert list(fitur.index) == list(acuan.index)
    profil_cols = [c for c in KOLOM_PROFIL if c != "kode_rs"]
    pd.testing.assert_frame_equal(fitur[profil_cols].fillna("").astype(str), acuan[profil_cols].fillna("").astype(str))
    fitur_cols = [c for c in acuan.columns if c not in profil_cols]
    a = fitur[fitur_cols].apply(pd.to_numeric).to_numpy(dtype=float)
    b = acuan[fitur_cols].apply(pd.to_numeric).fillna(0).to_numpy(dtype=float)
    assert np.array_equal(a, b)


@pytest.mark.skipif(not ada_data_lama, reason="data lama tidak ada")
def test_bersihkan_menghasilkan_ulang_data_bersih_csv_lama():
    fitur = pd.read_csv(os.path.join(ML, "fitur.csv"), dtype=str)
    bersih, dibuang = bersihkan(fitur)
    lama = pd.read_csv(os.path.join(ML, "data_bersih.csv"), dtype={"kode_rs": str})
    assert len(dibuang) == 12
    assert list(bersih.columns) == list(lama.columns)
    pd.testing.assert_frame_equal(bersih, lama, check_dtype=False)
