# distribusi-pupuk-bersubsidi

Optimasi distribusi pupuk bersubsidi dari gudang ke kios dengan model transportasi (PuLP), pengecekan defisit stok, dan laporan Markdown.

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
