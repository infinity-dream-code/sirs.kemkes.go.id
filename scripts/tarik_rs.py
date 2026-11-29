"""
Tarik data seluruh RS yang terdaftar di SIRS (profil, tempat tidur, layanan, SDM)
ke data/tarikan_<tanggal>/mentah/. Tarikan lama di data/raw tidak disentuh.

Aman dilanjutkan: RS yang profilnya sudah tersimpan dilewati, jadi kalau terputus cukup jalankan lagi.
Pakai:  python scripts/tarik_rs.py [YYYY-MM-DD]     (tanggal default: hari ini)
"""

import csv
import logging
import os
import sys
import time
from datetime import date

import requests

from lokasi_data import mentah

BASE_DIR = os.path.join(os.path.dirname(__file__), "..")
URL_REKAP = "https://sirs.kemkes.go.id/fo/home/rekap_rs_all?id=0"
HEADERS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0"}
BATCH = 25          # simpan ke disk tiap sekian RS
PUTARAN_MAKS = 3    # RS yang gagal dicoba lagi sampai sekian putaran

KOLOM_TT = ["kode_rs", "kelas_tt", "jumlah_tt"]
KOLOM_LAYANAN = ["kode_rs", "layanan"]
KOLOM_SDM = ["kode_rs", "grup_sdm", "jenis_sdm", "jumlah_sdm"]
KOLOM_DAFTAR = ["kode", "nama", "nama_prop", "kab", "alamat", "TELEPON", "pemilik", "kelas", "jenis"]

log = logging.getLogger("tarik_rs")


def _norm(kode) -> str:
    return str(kode).strip().zfill(7)


def kode_belum_ada(kode_sirs, kode_data) -> list[str]:
    """Kode yang ada di SIRS tetapi belum ada di data, unik dan terurut."""
    ada = {_norm(k) for k in kode_data}
    return sorted({_norm(k) for k in kode_sirs} - ada)


def profil_valid(profil) -> bool:
    """Halaman yang terbaca tetapi tanpa nama RS dianggap gagal."""
    return bool(str(profil.get("nama_rs", "")).strip())


def kode_sudah_diambil(folder) -> list[str]:
    """Kode RS yang profilnya sudah tersimpan di folder (profil ditulis terakhir, jadi tanda 'selesai')."""
    path = os.path.join(folder, "data_profil_rs.csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8-sig", newline="") as f:
        return [_norm(r["kode_rs"]) for r in csv.DictReader(f)]


def tambah_csv(path, baris, kolom):
    """Tambahkan baris ke akhir berkas CSV; header ditulis hanya saat berkas baru dibuat."""
    if not baris:
        return
    baru = not os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=kolom, extrasaction="ignore")
        if baru:
            w.writeheader()
        w.writerows(baris)


def _muat_parser():
    """repair_profil dan scraper_sirs membuat file log saat diimpor; matikan itu."""
    asli = logging.FileHandler
    logging.FileHandler = lambda *a, **k: logging.NullHandler()
    try:
        import repair_profil
        import scraper_sirs
    finally:
        logging.FileHandler = asli
    return repair_profil, scraper_sirs


def _simpan(folder, batch, kolom_profil):
    """Profil ditulis paling akhir: RS dianggap selesai hanya bila semua datanya sudah tersimpan."""
    tambah_csv(os.path.join(folder, "data_tempat_tidur.csv"), batch["tt"], KOLOM_TT)
    tambah_csv(os.path.join(folder, "data_layanan.csv"), batch["layanan"], KOLOM_LAYANAN)
    tambah_csv(os.path.join(folder, "data_sdm.csv"), batch["sdm"], KOLOM_SDM)
    tambah_csv(os.path.join(folder, "data_profil_rs.csv"), batch["profil"], kolom_profil)
    for isi in batch.values():
        isi.clear()


def main(tanggal=None):
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    tanggal = tanggal or f"{date.today():%Y-%m-%d}"
    folder = mentah(BASE_DIR, tanggal)
    os.makedirs(folder, exist_ok=True)
    rp, ss = _muat_parser()

    daftar = requests.get(URL_REKAP, headers=HEADERS, timeout=90).json()["data"]
    with open(os.path.join(folder, "daftar_kode_sirs.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=KOLOM_DAFTAR, extrasaction="ignore")
        w.writeheader()
        w.writerows({**d, "kode": _norm(d["kode"])} for d in daftar)
    semua = sorted({_norm(d["kode"]) for d in daftar})
    log.info("Daftar SIRS: %d RS | folder: %s", len(semua), os.path.abspath(folder))

    batch = {"profil": [], "tt": [], "layanan": [], "sdm": []}
    for putaran in range(1, PUTARAN_MAKS + 1):
        belum = kode_belum_ada(semua, kode_sudah_diambil(folder))
        if not belum:
            break
        log.info("Putaran %d: %d RS belum diambil", putaran, len(belum))
        for i, kode in enumerate(belum, 1):
            soup = rp.fetch(kode)
            p = rp.parse(soup, kode) if soup is not None else None
            if p is None or not profil_valid(p):
                log.warning("[%d/%d] %s GAGAL", i, len(belum), kode)
            else:
                t, l, s = ss.parse_tempat_tidur(soup, kode), ss.parse_layanan(soup, kode), ss.parse_sdm(soup, kode)
                batch["profil"].append(p)
                batch["tt"].extend(t)
                batch["layanan"].extend(l)
                batch["sdm"].extend(s)
                log.info("[%d/%d] %s %s | kelas %s | TT %d, layanan %d, SDM %d", i, len(belum), kode,
                         p["nama_rs"], p["kelas"], len(t), len(l), len(s))
            if len(batch["profil"]) >= BATCH:
                _simpan(folder, batch, rp.COLS)
            time.sleep(rp.DELAY)
        _simpan(folder, batch, rp.COLS)
        if kode_belum_ada(semua, kode_sudah_diambil(folder)) and putaran < PUTARAN_MAKS:
            log.info("Jeda 60 detik sebelum mengulang RS yang gagal")
            time.sleep(60)

    sisa = kode_belum_ada(semua, kode_sudah_diambil(folder))
    log.info("SELESAI: %d dari %d RS tersimpan. Belum berhasil: %s",
             len(semua) - len(sisa), len(semua), sisa or "tidak ada")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
