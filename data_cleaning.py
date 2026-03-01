import pandas as pd

def clean_deals_data(raw_json):

    boards = raw_json.get("data", {}).get("boards", [])

    if not boards:
        return pd.DataFrame()

    items = boards[0].get("items_page", {}).get("items", [])

    cleaned = []

    for item in items:
        record = {
            "deal_name": item.get("name"),
            "revenue": None,
            "sector": None,
            "status": None,
            "close_date": None
        }

        for col in item.get("column_values", []):
            col_id = col.get("id")
            value = col.get("text")

            if col_id == "numeric_mm10xsep":
                record["revenue"] = value

            elif col_id == "color_mm10yybs":
                record["sector"] = value

            elif col_id == "color_mm10dk2r":
                record["status"] = value

            elif col_id and col_id.startswith("date_"):
                record["close_date"] = value

        cleaned.append(record)

    df = pd.DataFrame(cleaned)

    if df.empty:
        return df

    df["revenue"] = (
        df["revenue"]
        .astype(str)
        .str.replace(",", "", regex=False)
    )

    df["revenue"] = pd.to_numeric(df["revenue"], errors="coerce")

    df["sector"] = (
        df["sector"]
        .fillna("unknown")
        .replace("", "unknown")
        .str.lower()
        .str.strip()
    )

    df["close_date"] = pd.to_datetime(df["close_date"], errors="coerce")

    return df