"""
Bangun fitur lebar lalu bersihkan hasil tarikan SIRS (data/tarikan_<tanggal>/mentah -> .../olahan).

Aturan penamaan kolom dan langkah pembersihan di sini meniru fitur.csv dan Step 8 di 01_eda.ipynb;
test_olah_tarikan.py membuktikan keduanya menghasilkan ulang fitur.csv dan data_bersih.csv tarikan lama.
Kolom fitur dibuat persis sama dengan fitur.csv lama (802 kolom) supaya hasilnya bisa dibandingkan.

Pakai:  python scripts/olah_tarikan.py [YYYY-MM-DD]
"""

import csv
import os
import sys

import pandas as pd

from lokasi_data import mentah, olahan

BASE_DIR = os.path.join(os.path.dirname(__file__), "..")

KOLOM_PROFIL = ["kode_rs", "nama_rs", "jenis", "kelas", "status_blu", "kepemilikan",
                "direktur", "alamat", "telepon", "luas_tanah", "luas_bangunan",
                "akreditasi", "provinsi", "kabkota", "kecamatan", "lat", "lon"]
KOLOM_BUANG = ["lon", "lat", "akreditasi", "kecamatan", "luas_tanah", "luas_bangunan",
               "nama_rs", "direktur", "alamat", "telepon"]
KOLOM_ID = ["kode_rs", "jenis", "kelas", "status_blu", "kepemilikan", "provinsi", "kabkota"]


def kunci_label(label, maks=None) -> str:
    """Spasi, '/' dan '-' masing-masing jadi '_' (tidak digabung); tanda lain dibiarkan."""
    s = str(label).strip().lower().replace(" ", "_").replace("/", "_").replace("-", "_")
    return s[:maks] if maks else s


def peta_kolom_sdm(labels) -> dict[str, str]:
    """Label jenis SDM mentah -> nama kolom (tanpa 'sdm_'). Nama bentrok setelah dipotong 50
    karakter diberi akhiran _1, _2, ... menurut urutan abjad label mentah."""
    terpakai, peta = {}, {}
    for label in sorted({l for l in labels if str(l).strip()}):
        kunci = kunci_label(label, 50)
        n = terpakai.get(kunci, 0)
        peta[label] = kunci if n == 0 else f"{kunci}_{n}"
        terpakai[kunci] = n + 1
    return peta


def _kode7(df):
    df = df.copy()
    df["kode_rs"] = df["kode_rs"].astype(str).str.strip().str.zfill(7)
    return df


def isi_wilayah(profil, daftar):
    """Isi provinsi dan kabkota yang kosong dari daftar RS SIRS (kolom kode, nama_prop, kab).
    Halaman profil RS di SIRS tidak lagi memuat keduanya; nama di daftar sama persis dengan data lama."""
    profil = _kode7(profil)
    daftar = daftar.assign(kode=daftar["kode"].astype(str).str.strip().str.zfill(7)).set_index("kode")
    for kolom, sumber in (("provinsi", "nama_prop"), ("kabkota", "kab")):
        kosong = profil[kolom].fillna("").str.strip() == ""
        profil.loc[kosong, kolom] = profil.loc[kosong, "kode_rs"].map(daftar[sumber]).fillna("")
    return profil


def bangun_fitur(profil, tt, layanan, sdm, acuan_kolom, peta_sdm):
    """Satu baris per RS dengan kolom persis acuan_kolom. Label yang tidak punya kolom di acuan
    tidak dimasukkan sebagai kolom dan dilaporkan di daftar kedua (tetap dihitung di total_*)."""
    ada = set(acuan_kolom)
    profil, tt, layanan, sdm = _kode7(profil), _kode7(tt), _kode7(layanan), _kode7(sdm)
    tak_dikenal, bagian = [], []

    def pivot(df, label_col, nama_kolom, nilai, agg, awalan):
        nama = nama_kolom.map(lambda n: f"{awalan}{n}") if len(df) else pd.Series(dtype=str)
        asing = ~nama.isin(ada)
        tak_dikenal.extend(f"{awalan.rstrip('_')}: {l}" for l in pd.unique(df.loc[asing, label_col]))
        df = df[~asing].assign(_kolom=nama[~asing])
        if df.empty:
            return pd.DataFrame(index=pd.Index([], name="kode_rs"))
        return df.pivot_table(index="kode_rs", columns="_kolom", values=nilai, aggfunc=agg, fill_value=0)

    bagian.append(tt.groupby("kode_rs")["jumlah_tt"].sum().rename("total_tt"))
    bagian.append(layanan.groupby("kode_rs").size().rename("total_layanan"))
    bagian.append(sdm.groupby("kode_rs")["jumlah_sdm"].sum().rename("total_sdm"))

    bagian.append(pivot(tt, "kelas_tt", tt["kelas_tt"].map(kunci_label), "jumlah_tt", "sum", "tt_"))

    layanan = layanan.assign(nilai=1)
    bagian.append(pivot(layanan, "layanan", layanan["layanan"].map(lambda l: kunci_label(l, 50)), "nilai", "max", "layan_"))

    sdm_jenis = sdm[sdm["jenis_sdm"].str.strip() != ""]
    nama_jenis = sdm_jenis["jenis_sdm"].map(lambda l: peta_sdm.get(l, "?" + l))
    bagian.append(pivot(sdm_jenis, "jenis_sdm", nama_jenis, "jumlah_sdm", "sum", "sdm_"))

    sdm_grup = sdm[sdm["grup_sdm"].str.strip() != ""]
    bagian.append(pivot(sdm_grup, "grup_sdm", sdm_grup["grup_sdm"].map(lambda l: kunci_label(l, 40)),
                        "jumlah_sdm", "sum", "grpsdm_"))

    dasar = profil.set_index("kode_rs")
    fitur = pd.concat([b for b in bagian if len(b)], axis=1).reindex(dasar.index).fillna(0)
    hasil = dasar.join(fitur, how="left")
    hasil = hasil.reindex(columns=[c for c in acuan_kolom if c != "kode_rs"]).reset_index()
    angka = [c for c in acuan_kolom if c not in KOLOM_PROFIL]
    hasil[angka] = hasil[angka].fillna(0)
    for luas in ("luas_tanah", "luas_bangunan"):  # di fitur.csv lama teks seperti "3880 m2" jadi kosong
        hasil[luas] = pd.to_numeric(hasil[luas], errors="coerce")
    return hasil[acuan_kolom], tak_dikenal


def bersihkan(fitur):
    """Langkah Step 8 di 01_eda.ipynb: buang kolom non-fitur, ubah fitur ke angka (kosong = 0),
    lalu buang RS yang semua fiturnya 0. Mengembalikan (data bersih, kode RS yang dibuang)."""
    df = fitur.drop(columns=KOLOM_BUANG)
    kolom_fitur = [c for c in df.columns if c not in KOLOM_ID]
    df[kolom_fitur] = df[kolom_fitur].apply(pd.to_numeric, errors="coerce").fillna(0)
    kosong = (df[kolom_fitur] == 0).all(axis=1)
    return df[~kosong].reset_index(drop=True), df.loc[kosong, "kode_rs"].tolist()


def main(tanggal):
    dari, ke = mentah(BASE_DIR, tanggal), olahan(BASE_DIR, tanggal)
    os.makedirs(ke, exist_ok=True)
    rd = lambda path: pd.read_csv(path, dtype=str, keep_default_na=False)
    angka = lambda df, kolom: df.assign(**{kolom: pd.to_numeric(df[kolom])})

    # acuan kolom dan peta SDM dari tarikan lama (data/raw, data/ml)
    acuan = list(pd.read_csv(os.path.join(BASE_DIR, "data", "ml", "fitur.csv"), nrows=0).columns)
    peta_sdm = peta_kolom_sdm(rd(os.path.join(BASE_DIR, "data", "raw", "data_sdm.csv"))["jenis_sdm"])

    profil = isi_wilayah(rd(os.path.join(dari, "data_profil_rs.csv")), rd(os.path.join(dari, "daftar_kode_sirs.csv")))
    tt = angka(rd(os.path.join(dari, "data_tempat_tidur.csv")), "jumlah_tt")
    sdm = angka(rd(os.path.join(dari, "data_sdm.csv")), "jumlah_sdm")
    layanan = rd(os.path.join(dari, "data_layanan.csv"))

    fitur, tak_dikenal = bangun_fitur(profil, tt, layanan, sdm, acuan, peta_sdm)
    bersih, dibuang = bersihkan(fitur)

    fitur.to_csv(os.path.join(ke, "fitur.csv"), index=False, encoding="utf-8-sig")
    bersih.to_csv(os.path.join(ke, "data_bersih.csv"), index=False, encoding="utf-8-sig")
    nama = profil.set_index("kode_rs")["nama_rs"]
    with open(os.path.join(ke, "rs_dibuang_semua_fitur_nol.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["kode_rs", "nama_rs"])
        w.writerows((k, nama.get(k, "")) for k in dibuang)
    with open(os.path.join(ke, "label_tak_dikenal.csv"), "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["label"])
        w.writerows([l] for l in tak_dikenal)

    print(f"RS ditarik          : {len(fitur)}")
    print(f"Dibuang (semua nol) : {len(dibuang)}")
    print(f"Data bersih         : {bersih.shape}")
    print(f"Label tak dikenal   : {len(tak_dikenal)}")
    print(f"Provinsi/kabkota kosong: {int((bersih['provinsi'].fillna('') == '').sum())}/{int((bersih['kabkota'].fillna('') == '').sum())}")
    print(f"Tersimpan di        : {os.path.abspath(ke)}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-10-12")
