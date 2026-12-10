# Maven-Toys-Challenge – Power Bi Project

## Overview

This project was developed as part of the Maven Toys Challenge, where I acted as a Business Intelligence Consultant for Maven Toys, a fictitious toy retail chain operating across Mexico. The goal was to analyze historical sales and inventory data to identify performance trends and support a data-driven store expansion strategy.

## Business Problem

Maven Toys is planning to expand its physical store presence and requires clear, actionable insights to determine:

Which store locations perform best

Which product categories drive the highest demand

When sales and profit peak throughout the year

This analysis supports strategic decisions around where to expand, what to sell, and when to scale.

## Data & Tools

Dataset: Mexico Toy Sales (Maven Analytics)

Data Scope: Sales transactions, products, stores, inventory, revenue, and profit

Tools Used:

Power BI

DAX for KPI creation

Data modeling and time-series analysis

## Dashboard Summary

A single-page executive dashboard was designed to provide a clear and concise view of business performance, featuring:

Key KPIs: Total Orders, Total Revenue, Total Profit

Time-Series Analysis: Monthly revenue and profit trends

Product Performance: Orders by product category

Store Analysis: Performance by store location with interactive filtering

The dashboard enables stakeholders to quickly identify trends, compare performance, and explore insights interactively.

## Key Insights

Toys and Art & Crafts are the highest-performing product categories by order volume.

Revenue and profit exhibit seasonal patterns, indicating optimal timing for new store launches.

Certain store location types consistently outperform others, providing a strong blueprint for expansion.

Overall profitability trends suggest the business is well-positioned for sustainable growth.

## Strategic Recommendation

Based on the analysis, Maven Toys should:

Expand into store locations with proven high performance

Prioritize inventory for top-selling product categories

Time expansion initiatives to align with peak sales periods

These actions reduce risk and maximize return on investment for future store openings.

## Dashboard 
<img width="1425" height="698" alt="image" src="https://github.com/user-attachments/assets/58293b30-c160-40ab-9dc3-9a1188ef8b53" />




## Key findings (computed from the repo CSVs)

- **829,262 orders** (Jan 2022 – Sep 2023), 1,090,565 units, **$14.44M revenue** and **$4.01M profit** (27.8% margin) across 50 stores
- **Toys lead revenue** ($5.09M, 221K orders), but **Electronics earn nearly the same profit on far fewer orders** ($1.00M profit from 99K orders vs Toys' $1.08M from 221K) — margin, not volume, is the expansion lever
- **Airport stores are the most productive per location:** $429,908 revenue per store vs ~$273K–283K for Downtown/Commercial/Residential
- **Colorbuds is the profit engine** ($834,944 profit — more than double the next product), while Lego Bricks lead revenue ($2.39M)
- **Seasonality:** December runs 1.28× the average month; the strongest month was March 2023 ($883,516)
- Top store: Maven Toys Ciudad de Mexico 2 ($554,553 revenue)

**Expansion read:** prioritize Electronics assortment and airport-format locations; protect Colorbuds stock ahead of December peaks.

## Interactive Streamlit App

A Streamlit companion app (`app.py`) rebuilds the dashboard as an interactive web app over the same CSVs: filter by product category, store location, and date range, with KPIs (orders, revenue, profit, units), monthly seasonality, category and location breakdowns, and a store performance table.

```bash
pip install -r requirements.txt
streamlit run app.py
```
