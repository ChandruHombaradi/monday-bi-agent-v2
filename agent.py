from datetime import datetime
from monday_api import fetch_deals
from data_cleaning import clean_deals_data
from bi_engine import (
    generate_pipeline_summary,
    revenue_by_sector,
    detect_pipeline_risk
)

def handle_query(user_query):

    raw_data = fetch_deals()
    print(raw_data)
    df = clean_deals_data(raw_data)

    current_year = None
    current_quarter = None

    query = user_query.lower()

    if "risk" in query:
        return {
            "trace": "🔎 Live monday API call executed",
            "response": detect_pipeline_risk(
                df,
                year=current_year,
                quarter=current_quarter
            )
        }

    if "sector" in query:
        return {
            "trace": "🔎 Live monday API call executed",
            "response": revenue_by_sector(
                df,
                year=current_year,
                quarter=current_quarter
            )
        }

    if "pipeline" in query or "summary" in query:
        return {
            "trace": "🔎 Live monday API call executed",
            "response": generate_pipeline_summary(
                df,
                year=current_year,
                quarter=current_quarter
            )
        }

    return {
        "trace": "🔎 Live monday API call executed",
        "response": "Ask about pipeline summary, sector performance, or risks."
    }