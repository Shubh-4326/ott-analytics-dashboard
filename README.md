# 🎬 OTT Analytics Ultimate Dashboard

A professional Netflix-style analytics dashboard built with **Python**, **Streamlit**, **Pandas** & **Plotly**.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=flat-square&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-1.35%2B-FF4B4B?style=flat-square&logo=streamlit)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

## ✨ Features

- 🎯 Filter by content type, genre, minimum rating, and title search
- 📊 Live analytics: genre breakdown, rating distribution, content mix, year-over-year trend
- 🤖 Genre-aware AI-style recommendation engine
- 🔥 Trending titles grid
- 📥 CSV export of the full dataset
- 🌑 Custom Netflix-style dark theme

## 🚀 Quick Start

```bash
git clone https://github.com/your-username/ott-analytics-dashboard.git
cd ott-analytics-dashboard
pip install -r requirements.txt
streamlit run app.py
```

Open **http://localhost:8501** in your browser.

> No dataset? The app ships with a built-in 25-title sample dataset and works out of the box.
> To use real data, place a `netflix_titles.csv` (e.g. from [Kaggle](https://www.kaggle.com/datasets/shivamb/netflix-shows)) in the project root.

## 📁 Project Structure

```
ott_dashboard/
├── app.py                  # Main entry point
├── config.py                # Page config & global CSS
├── requirements.txt
├── LICENSE
├── .gitignore
│
├── data/
│   └── loader.py             # Data loading & preprocessing
│
└── components/
    ├── sidebar.py            # Sidebar filters
    ├── kpi.py                 # KPI metric cards
    ├── charts.py              # Plotly charts
    ├── recommendations.py     # AI recommendation engine
    └── trending.py             # Trending Now section
```

## 🛠️ Tech Stack

- [Streamlit](https://streamlit.io/) — UI framework
- [Plotly](https://plotly.com/python/) — Interactive charts
- [Pandas](https://pandas.pydata.org/) — Data manipulation

## 📄 License

MIT — see [LICENSE](LICENSE) for details.

