"""Cek defisit stok gudang terhadap total permintaan kios per komoditas."""
from transportation_lp import load_data, ITEMS, solve_transport


def deficit_by_item():
    gudang, kios = load_data()
    rows = []
    for i in ITEMS:
        stock = float(gudang["stock_" + i].sum()); demand = float(kios["demand_" + i].sum())
        rows.append({"item": i, "stok_ton": round(stock, 1), "permintaan_ton": round(demand, 1),
                     "defisit_ton": round(max(0.0, demand - stock), 1),
                     "rasio_terpenuhi": round(min(stock, demand) / demand, 3)})
    return rows


def kiosk_shortfall():
    res = solve_transport()
    return {"shortfalls": res["shortfalls"], "n": len(res["shortfalls"])}


if __name__ == "__main__":
    for r in deficit_by_item():
        print(r)
    s = kiosk_shortfall()
    print("kios terdampak kekurangan:", len({x["kiosk"] for x in s["shortfalls"]}))
