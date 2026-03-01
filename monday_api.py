import requests
import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("MONDAY_API_KEY")
DEALS_BOARD_ID = os.getenv("DEALS_BOARD_ID")

headers = {
    "Authorization": API_KEY,
    "Content-Type": "application/json"
}

def fetch_deals():
    query = f"""
    query {{
      boards(ids: {DEALS_BOARD_ID}) {{
        items_page(limit: 500) {{
          items {{
            id
            name
            column_values {{
              id
              text
            }}
          }}
        }}
      }}
    }}
    """

    response = requests.post(
        "https://api.monday.com/v2",
        json={"query": query},
        headers=headers
    )

    return response.json()