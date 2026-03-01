📊 Monday.com Business Intelligence Agent
🚀 Overview

This project implements a live Business Intelligence agent that integrates with monday.com and answers founder-level questions using real-time board data.

The system:

Fetches live data via monday.com GraphQL API

Cleans and normalizes messy business data

Aggregates revenue and pipeline metrics

Detects operational risks

Provides conversational responses via Streamlit

Displays visible tool-call execution trace

The application is deployed as a live hosted prototype.

🏗 Architecture

The system follows a layered design:

Streamlit UI
→ Agent Layer (Intent Routing)
→ BI Engine (Aggregation & Risk Logic)
→ Data Cleaning Layer
→ Live monday.com API

Components

API Layer

Executes live GraphQL queries

No caching (fresh data per query)

Handles authentication and error responses

Data Cleaning

Normalizes revenue values

Standardizes sector labels

Parses close dates safely

Handles null and inconsistent values

BI Engine

Pipeline summary

Revenue by sector

Revenue by quarter

Late-stage pipeline risk detection

Agent Layer

Rule-based intent detection

Routes queries to appropriate BI functions

Includes visible trace:
🔎 Live monday API call executed

UI

Built with Streamlit

Chat interface

Session memory

Spinner during API calls

💬 Example Queries

How is our pipeline this quarter?

Show sector performance.

Which sector is driving the most revenue?

Are there any risks in the pipeline?

🧪 Local Setup

Clone the repository

Install dependencies:

pip install -r requirements.txt

Create a .env file:

MONDAY_API_KEY=your_api_key
DEALS_BOARD_ID=your_board_id

Run the app:

streamlit run app.py or Python -m streamlit run app.py
☁ Deployment

Deployed using:

GitHub

Streamlit Community Cloud

Environment variables for secure API key management

Secrets must be configured in Streamlit Cloud using:

MONDAY_API_KEY = "your_api_key"
DEALS_BOARD_ID = "your_board_id"
🎯 Design Principles

Real-time API execution (no caching)

Defensive data handling

Deterministic intent routing

Transparent tool-call visibility

Production-style deployment

📌 Outcome

This project demonstrates live API orchestration, resilient data processing, executive-level aggregation, and conversational routing within a clean, deployable architecture.
