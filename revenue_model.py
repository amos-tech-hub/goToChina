#!/usr/bin/env python3
"""
来华就医 App（针对海外用户）收益与敏感性测算模型
包含两种商业模式对比：
  模式 A：纯 App 订阅 / 买断工具（指南、挂号助手、医学翻译）
  模式 B：跨境医疗陪诊 / 转诊服务（Web/私域获客，高客单服务费或民营医院合规渠道费）

运行方式：
  python3 revenue_model.py
可直接修改下方 CONFIG 参数重跑。
"""

# ==========================================
# 模式 A：纯 App（订阅 / 一次性付费）参数配置
# ==========================================
MODEL_A_CONFIG = {
    "price_usd": 9.99,           # 标价（美元，假设单次通行证或月订）
    "vat_rate": 0.10,            # 综合税率估算（美/欧/澳混合）
    "apple_cut": 0.15,           # Apple 小企业计划 15% 抽成
    "arpdau_ad": 0.004,          # 广告 ARPDAU（医疗/内容类，低）
    "dau_mau_ratio": 0.15,       # 极低频旅行/就医工具，DAU/MAU 偏低
    "fixed_cost_monthly": 300.0, # 服务器、API翻译、法律/主体摊销（$/月）
    "base_mau": 5000,            # 基准情景第 12 个月 MAU（细分小众词 ASO 上限估算）
    "base_conv": 0.02,           # 基准付费转化率 2%
    "pass_threshold_monthly": 1500.0,  # 闸门4月净利通过线（$）
}

# ==========================================
# 模式 B：跨境就医服务 / 陪诊 / 民营转诊 参数配置
# ==========================================
MODEL_B_CONFIG = {
    "monthly_leads": 60,         # 每月有效咨询线索（来自 SEO/TikTok/YouTube）
    "lead_to_deal_rate": 0.10,   # 线索成交率 10% -> 6 单/月
    "avg_service_fee": 600.0,    # 单均服务费/渠道毛收入（陪诊+预约+翻译，或民营牙科/体检返佣）
    "delivery_cost_per_deal": 220.0, # 单均线下交付成本（双语陪诊员、交通、翻译）
    "cac_per_lead": 15.0,        # 单线索获客成本（内容营销+少量投流）
    "fixed_cost_monthly": 500.0, # 网站、主体记账、合规成本
}


def net_price(price: float, vat: float, cut: float) -> float:
    return price / (1.0 + vat) * (1.0 - cut)


def run_model_a():
    cfg = MODEL_A_CONFIG
    np = net_price(cfg["price_usd"], cfg["vat_rate"], cfg["apple_cut"])

    print("=" * 68)
    print("【模式 A】纯 App 变现模型（订阅/单次付费 + 少量广告）")
    print(f"标价: ${cfg['price_usd']:.2f} -> 扣税与苹果15%抽成后净单价: ${np:.2f}")
    print(f"月固定成本: ${cfg['fixed_cost_monthly']:.0f} | 通过线: >= ${cfg['pass_threshold_monthly']:.0f}/月")
    print("-" * 68)

    # 基准情景
    base_sub = cfg["base_mau"] * cfg["base_conv"] * np
    base_ad = cfg["base_mau"] * cfg["dau_mau_ratio"] * cfg["arpdau_ad"] * 30
    base_net = base_sub + base_ad - cfg["fixed_cost_monthly"]
    # 12 个月爬坡累计（假设线性爬坡，均值约为第12个月的 55%）
    cum_12m = (base_sub + base_ad) * 0.55 * 12 - cfg["fixed_cost_monthly"] * 12

    print(f"基准情景 (MAU={cfg['base_mau']:,}, 转化={cfg['base_conv']*100:.1f}%):")
    print(f"  付费净收: ${base_sub:,.1f}/月 | 广告: ${base_ad:,.1f}/月 | 固定成本: -${cfg['fixed_cost_monthly']:,.0f}/月")
    print(f"  第 12 个月月净利: ${base_net:,.1f}/月  --> {'PASS' if base_net >= cfg['pass_threshold_monthly'] else 'NO-GO (低于$1,500红线)'}")
    print(f"  12 个月估算累计净利: ${cum_12m:,.1f}")
    print()

    # 敏感性矩阵：MAU x 转化率
    maus = [5000, 10000, 25000, 50000, 100000]
    convs = [0.01, 0.02, 0.03, 0.05]

    print("敏感性矩阵：月净利（美元/月）= MAU × 转化 × 净单价 + 广告 - 固定成本")
    header = f"{'MAU \\ 转化率':>12} | " + " | ".join(f"{c*100:>6.0f}%" for c in convs)
    print(header)
    print("-" * len(header))
    for m in maus:
        row = []
        for c in convs:
            sub = m * c * np
            ad = m * cfg["dau_mau_ratio"] * cfg["arpdau_ad"] * 30
            net = sub + ad - cfg["fixed_cost_monthly"]
            mark = "*" if net >= cfg["pass_threshold_monthly"] else " "
            row.append(f"${net:>6.0f}{mark}")
        print(f"{m:>12,} | " + " | ".join(row))
    print("(* 标注代表达到 >= $1,500/月 通过线)")
    print()


def run_model_b():
    cfg = MODEL_B_CONFIG
    deals = cfg["monthly_leads"] * cfg["lead_to_deal_rate"]
    gross_margin_per_deal = cfg["avg_service_fee"] - cfg["delivery_cost_per_deal"]
    cac_total = cfg["monthly_leads"] * cfg["cac_per_lead"]
    monthly_net = deals * gross_margin_per_deal - cac_total - cfg["fixed_cost_monthly"]

    print("=" * 68)
    print("【模式 B】高客单跨境就医服务 / 陪诊 / 民营转诊（Web + WhatsApp 交付）")
    print(f"单均收费/佣金: ${cfg['avg_service_fee']:.0f} | 单均交付成本: ${cfg['delivery_cost_per_deal']:.0f} | 单均毛利: ${gross_margin_per_deal:.0f}")
    print(f"月线索: {cfg['monthly_leads']} | 成交率: {cfg['lead_to_deal_rate']*100:.0f}% -> 月成交: {deals:.1f} 单")
    print(f"获客成本: ${cac_total:.0f}/月 | 固定成本: ${cfg['fixed_cost_monthly']:.0f}/月")
    print(f"月净利: ${monthly_net:,.0f}/月")
    print()

    # 敏感性矩阵：月成交单数 x 单均毛利
    deal_counts = [3, 5, 10, 20, 40]
    margins = [250, 400, 700, 1200]
    print("敏感性矩阵：月净利（美元/月，扣除 $1,400/月 固定+基础获客成本）")
    header = f"{'月单数 \\ 单毛利':>14} | " + " | ".join(f"${mg:>6}" for mg in margins)
    print(header)
    print("-" * len(header))
    for d in deal_counts:
        row = []
        for mg in margins:
            net = d * mg - (cac_total + cfg["fixed_cost_monthly"])
            row.append(f"${net:>6.0f}")
        print(f"{d:>14} | " + " | ".join(row))
    print("=" * 68)


if __name__ == "__main__":
    run_model_a()
    run_model_b()
