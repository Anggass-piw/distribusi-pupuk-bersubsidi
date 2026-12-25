"""Distribusi pupuk bersubsidi dari gudang ke kios dengan model transportasi (PuLP)."""
import math
from pathlib import Path
import pandas as pd
import pulp

ROOT = Path(__file__).resolve().parents[1]
ITEMS = ["urea_ton", "npk_ton"]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def load_data():
    gudang = pd.read_csv(ROOT / "data/warehouse_stock.csv")
    kios = pd.read_csv(ROOT / "data/kiosk_demand.csv")
    return gudang, kios


def solve_transport(cost_per_ton_km=1800.0, shortfall_penalty=150000.0):
    gudang, kios = load_data()
    prob = pulp.LpProblem("distribusi_pupuk", pulp.LpMinimize)
    x = {(g, k, i): pulp.LpVariable(f"x_{g}_{k}_{i}", lowBound=0)
         for g in gudang["warehouse"] for k in kios["kiosk"] for i in ITEMS}
    short = {(k, i): pulp.LpVariable(f"short_{k}_{i}", lowBound=0) for k in kios["kiosk"] for i in ITEMS}
    dist = {(g.warehouse, k.kiosk): haversine(g.lat, g.lon, k.lat, k.lon) for _, g in gudang.iterrows() for _, k in kios.iterrows()}
    prob += (pulp.lpSum(x[g, k, i] * dist[g, k] * cost_per_ton_km for g, k, i in x)
             + pulp.lpSum(short[k, i] * shortfall_penalty for k, i in short))
    for _, g in gudang.iterrows():
        for i in ITEMS:
            prob += pulp.lpSum(x[g["warehouse"], k, i] for k in kios["kiosk"]) <= g["stock_" + i]
    for _, k in kios.iterrows():
        for i in ITEMS:
            prob += pulp.lpSum(x[g, k["kiosk"], i] for g in gudang["warehouse"]) + short[k["kiosk"], i] == k["demand_" + i]
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    flows = [{"gudang": g, "kiosk": k, "item": i, "ton": round(v.value() or 0.0, 1)} for (g, k, i), v in x.items() if (v.value() or 0) > 1e-6]
    shortfalls = [{"kiosk": k, "item": i, "ton": round(v.value() or 0.0, 1)} for (k, i), v in short.items() if (v.value() or 0) > 1e-6]
    return {"status": pulp.LpStatus[prob.status], "flows": flows, "shortfalls": shortfalls,
            "total_cost_rp": round(float(pulp.value(prob.objective) or 0.0), 0), "gudang": gudang, "kiosk": kios}


if __name__ == "__main__":
    res = solve_transport()
    print("status:", res["status"], "| biaya total: Rp", f"{res['total_cost_rp']:,.0f}".replace(",", "."))
    print("aliran:", len(res["flows"]), "| kekurangan:", len(res["shortfalls"]))
