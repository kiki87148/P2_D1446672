# 班級：行銷二乙　姓名：林芮安　學號：D1446672
ads = [
    {"campaign": " A_Search ", "impressions": 1000,
     "clicks": 30, "cost": 600, "orders": 6},
    {"campaign": "B_Social", "impressions": 2000,
     "clicks": 40, "cost": 600, "orders": 3},
    {"campaign": "C_Video", "impressions": 0,
     "clicks": 0, "cost": 0, "orders": 0},
    {"campaign": "D_Email", "impressions": 500,
     "clicks": 20, "cost": 200, "orders": 0},
    {"campaign": "E_Retarget", "impressions": 1000,
     "clicks": 40, "cost": 900, "orders": 6},
    {"campaign": "F_Event", "impressions": 1000,
     "clicks": 0, "cost": 0, "orders": 0},
]
CTR_MIN = 0.03
CPA_LIMIT = 100


def calc_metrics(impressions, clicks, cost, orders):
    ctr = clicks / impressions if impressions != 0 else None
    cpa = cost / orders if orders != 0 else None
    return ctr, cpa


def decide(impressions, ctr, cpa, ctr_min=0.03, cpa_limit=100):
    if impressions == 0:
        return "尚無曝光"
    if ctr >= ctr_min and cpa is not None and cpa <= cpa_limit:
        return "加碼"
    if ctr >= ctr_min:
        return "觀察轉換"
    return "換素材"


def format_ctr(ctr):
    return "NA" if ctr is None else f"{ctr:.2%}"


def format_cpa(cpa):
    return "NA" if cpa is None else f"{cpa:.2f}"


def analyze(test_name, records, ctr_min, cpa_limit):
    boost = []
    counts = {"尚無曝光": 0, "加碼": 0, "觀察轉換": 0, "換素材": 0}
    total_imp = total_clicks = total_cost = total_orders = 0
    print(f"{test_name} | CTR_MIN={ctr_min:.2%} | CPA_LIMIT={cpa_limit:.2f}")
    for ad in records:
        name = ad["campaign"].strip().lower()
        imp = ad["impressions"]
        clicks = ad["clicks"]
        cost = ad["cost"]
        orders = ad["orders"]
        ctr, cpa = calc_metrics(imp, clicks, cost, orders)
        advice = decide(imp, ctr, cpa, ctr_min, cpa_limit)
        counts[advice] += 1
        if advice == "加碼":
            boost.append(name)
        total_imp += imp
        total_clicks += clicks
        total_cost += cost
        total_orders += orders
        print(f"{name} CTR={format_ctr(ctr)} CPA={format_cpa(cpa)}   建議={advice}")
    overall_ctr, overall_cpa = calc_metrics(
        total_imp, total_clicks, total_cost, total_orders)
    print(f"廣告數：{len(records)}")
    print("分類筆數：" + "、".join(f"{k}={v}" for k, v in counts.items()))
    print(f"加碼名單：{boost}")
    print(f"總曝光={total_imp} 總點擊={total_clicks}")
    print(f"總花費={total_cost} 總訂單={total_orders}")
    print(f"整體 CTR={format_ctr(overall_ctr)} 整體 CPA={format_cpa(overall_cpa)}")
    print()


analyze("測試一", ads, CTR_MIN, CPA_LIMIT)
analyze("測試二", ads, 0.04, CPA_LIMIT)
analyze("測試三", [ads[2]], CTR_MIN, CPA_LIMIT)
analyze("測試四", [], CTR_MIN, CPA_LIMIT)
