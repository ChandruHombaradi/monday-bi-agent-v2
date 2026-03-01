import pandas as pd

def revenue_by_sector(df, year=None, quarter=None):

    if df.empty:
        return pd.DataFrame()

    df = df.dropna(subset=["close_date"])

    if year:
        df = df[df["close_date"].dt.year == year]

    if quarter:
        df = df[df["close_date"].dt.quarter == quarter]

    result = (
        df.groupby("sector")["revenue"]
        .sum()
        .reset_index()
        .sort_values(by="revenue", ascending=False)
    )

    return result


def generate_pipeline_summary(df, year=None, quarter=None):

    if df.empty:
        return "No pipeline data available."

    df = df.dropna(subset=["close_date"])

    if year:
        df = df[df["close_date"].dt.year == year]

    if quarter:
        df = df[df["close_date"].dt.quarter == quarter]

    total_revenue = df["revenue"].sum()
    total_deals = len(df)

    top_sector = (
        df.groupby("sector")["revenue"]
        .sum()
        .sort_values(ascending=False)
        .index[0]
        if not df.empty else "N/A"
    )

    return f"""
📊 Pipeline Summary

Total Revenue: ₹{total_revenue:,.0f}
Total Deals: {total_deals}
Top Performing Sector: {top_sector}
"""


def detect_pipeline_risk(df, year=None, quarter=None):

    if df.empty:
        return "No pipeline data available."

    df = df.dropna(subset=["close_date"])

    if year:
        df = df[df["close_date"].dt.year == year]

    if quarter:
        df = df[df["close_date"].dt.quarter == quarter]

    risk = df[
        df["status"].str.contains(
            "Negotiation|Feasibility",
            case=False,
            na=False
        )
    ]

    if len(risk) > 0:
        return f"⚠️ {len(risk)} deals are stuck in late-stage pipeline."

    return "✅ No major pipeline risks detected."