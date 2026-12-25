# distribusi-pupuk-bersubsidi

![Language](https://img.shields.io/badge/Language-Python-3776AB?style=flat-square)
![Category](https://img.shields.io/badge/Domain-Transportasi%20%26%20Mobilitas-6366F1?style=flat-square)
![Portfolio](https://img.shields.io/badge/Portfolio-Indonesia%20Applied%20Math-0F172A?style=flat-square)

Optimasi distribusi pupuk bersubsidi dari gudang ke kios dengan model transportasi (PuLP), pengecekan defisit stok, dan laporan Markdown.

![Preview distribusi-pupuk-bersubsidi](assets/preview.png)

## Struktur Proyek

```
distribusi-pupuk-bersubsidi/
├── .gitignore
├── requirements.txt
├── data/
│   ├── kiosk_demand.csv
│   ├── warehouse_stock.csv
├── src/
│   ├── deficit_check.py
│   ├── report.py
│   ├── transportation_lp.py
```

## Cara Menjalankan

```bash
pip install -r requirements.txt
python src/transportation_lp.py
python src/deficit_check.py
python src/report.py
```


## Catatan Data

Data di folder `data/` adalah data sintetis/contoh yang dihasilkan dengan seed tetap
agar proyek dapat dijalankan langsung. Ganti dengan data asli (BMKG, BPS, OpenStreetMap,
dsb.) dengan skema kolom yang sama.

## Lisensi

MIT

---

> Bagian dari portofolio **100 Proyek Matematika Terapan & Pemodelan Data Indonesia** oleh [@Anggass-piw](https://github.com/Anggass-piw).
