"""Laporan distribusi pupuk bersubsidi."""
from transportation_lp import solve_transport
from deficit_check import deficit_by_item


def build_report():
    res = solve_transport()
    lines = ["# Laporan Distribusi Pupuk Bersubsidi", "",
             f"- Status solver: {res['status']}",
             f"- Estimasi biaya distribusi: Rp {res['total_cost_rp']:,.0f}".replace(",", "."),
             f"- Jumlah pengiriman: {len(res['flows'])}", "",
             "## Neraca Komoditas", "", "| Komoditas | Stok (ton) | Permintaan (ton) | Defisit (ton) | Rasio terpenuhi |", "|---|---|---|---|---|"]
    for d in deficit_by_item():
        lines.append(f"| {d['item']} | {d['stok_ton']} | {d['permintaan_ton']} | {d['defisit_ton']} | {d['rasio_terpenuhi']:.1%} |")
    lines += ["", "## Kekurangan di Kios", ""]
    lines += [f"- {s['kiosk']} - {s['item']}: {s['ton']} ton" for s in res["shortfalls"]] or ["- Tidak ada"]
    return "\n".join(lines)


if __name__ == "__main__":
    print(build_report())
