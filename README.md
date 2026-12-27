# 🌙 Zippto Night Owl Analytics

### Data Analyst (Gen AI) – India AI Open Hackathon

An interactive business intelligence dashboard designed to analyse midnight-to-4 AM grocery delivery performance across four cities.

## 📌 Project Overview

Zippto is a 10-minute grocery delivery platform that introduced midnight delivery services between 12 AM and 4 AM.

This project analyses delivery performance, customer behaviour, order trends, experiment outcomes and business contribution to help understand the effectiveness of the night delivery initiative.

## 🎯 Project Objectives

- Analyse night-time order performance across four cities.
- Evaluate business performance using key performance indicators.
- Understand customer repeat behaviour.
- Compare Free Delivery and Control experiment groups.
- Examine hourly and weekly order trends.
- Support data-driven business decisions.

## 📊 Dashboard Features

- **Business Performance:** Total Orders, GMV and Average Order Value.
- **Contribution Analysis:** Fully Loaded Contribution per Order.
- **Customer Analytics:** Repeat Customer Rate.
- **Delivery Performance:** On-Time Delivery Rate.
- **Hourly Analysis:** Order volume by hour.
- **City Analysis:** Compare performance across cities.
- **Weekly Trends:** Track order growth over time.
- **Experiment Comparison:** Compare Free Delivery and Control groups.
- **Interactive Filters:** Filter by city, hour band, week and experiment group.
- **Order Details:** Explore individual order records.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and application logic |
| Pandas | Data processing |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| GitHub | Source code management |
| Hugging Face | Large dataset hosting |
| Streamlit Community Cloud | Dashboard deployment |

## 🏗️ Project Architecture

1. **Data Source:** Order dataset hosted on Hugging Face.
2. **Data Processing:** Python and Pandas process and analyse the data.
3. **Visualization:** Plotly generates interactive charts.
4. **Dashboard:** Streamlit displays KPIs, filters and business insights.
5. **Deployment:** Streamlit Community Cloud hosts the live application.

## 📁 Project Structure

```text
zippto-night-owl-dashboard/
│
├── app.py
├── requirements.txt
├── fixed_cost_by_city_date.csv
├── kpi_summary.csv
├── Zippto_Night_Owl_Analysis.ipynb
└── README.md
```

## 🚀 Live Dashboard

[Open Zippto Night Owl Analytics](https://zippto-nightowl-analytics-2026.streamlit.app/)

## 📂 Dataset

The complete orders dataset is hosted separately on Hugging Face.

[View Zippto Night Owl Dataset](https://huggingface.co/datasets/dharanika2301/zippto-night-owl-data)

## 💻 Run Locally

Clone the repository:

```bash
git clone https://github.com/dharanika0723/zippto-night-owl-dashboard.git
```

Navigate to the project folder:

```bash
cd zippto-night-owl-dashboard
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run app.py
```

## 🏁 Project Information

**Project:** Zippto Night Owl Analytics

**Hackathon:** India AI Open Hackathon

**Track:** Data Analyst (Gen AI)

---

*Turning grocery delivery data into meaningful business insights.* 🌙
