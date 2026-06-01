# 🎬 Bollywood Movies Analytics Dashboard

A multi-page interactive **Streamlit dashboard** that analyzes 70 years of Bollywood cinema (1950–2019) using Exploratory Data Analysis, statistical insights, and a simple machine learning model.

Built as an academic project for a statistics course, focusing on **EDA, visualization, and data storytelling** with clean, beginner-friendly Python code.

---

## 📸 Dashboard Preview

| Overview Dashboard | Genre Analysis | Rating Analysis |
|---|---|---|
| KPIs + 5 interactive charts | Genre frequency, trends, ratings | Histogram, box plot, scatter, correlation |

| Actor & Director | Time Trends | ML Predictor |
|---|---|---|
| Top 15 by count & quality | Decade-wise production & ratings | Random Forest: High vs Low rating |

> **Live Demo:** [https://bollywood-dashboard.streamlit.app](https://bollywood-dashboard.streamlit.app) *(update with your actual URL after deployment)*

---

## 🎯 Project Objective

- Build an interactive multi-page web dashboard using **Streamlit**
- Apply **EDA techniques** (groupby, value_counts, crosstab, describe) to a real dataset
- Create **30+ interactive charts** using Plotly (bar, line, histogram, scatter, heatmap, violin, pie)
- Implement **dynamic filters** (year slider, genre dropdown) that update all charts in real time
- Include a **simple ML model** (Random Forest) to predict movie rating categories
- Provide **statistical interpretations** below every chart

---

## 📊 Dataset

**Source:** [TIMDB (The Indian Movie Database)](https://www.kaggle.com/datasets/pncnmnp/the-indian-movie-database) on Kaggle

| Detail | Value |
|---|---|
| Total Movies | ~4,500+ |
| Year Range | 1950 – 2019 |
| Data Origin | Scraped from IMDb + Wikipedia |
| Files Used | `bollywood_full.csv` + `bollywood_crew.csv` |
| Merge Key | `imdb_id` |

### Key Columns

| Column | Description | Source File |
|---|---|---|
| `title` | Movie name | bollywood_full.csv |
| `year_of_release` | Release year | bollywood_full.csv |
| `genres` | Pipe-separated genres (e.g., `Drama\|Romance`) | bollywood_full.csv |
| `imdb_rating` | IMDb rating (0–10) | bollywood_full.csv |
| `imdb_votes` | Number of IMDb votes | bollywood_full.csv |
| `runtime` | Duration in minutes | bollywood_full.csv |
| `actors` | Pipe-separated actor names | bollywood_full.csv |
| `directors` | Pipe-separated director names | bollywood_crew.csv |

### Derived Columns (created in data_loader.py)

| Column | How It's Created |
|---|---|
| `genre` | First value from pipe-separated `genres` |
| `lead_actor` | First value from pipe-separated `actors` |
| `director` | First value from pipe-separated `directors` |
| `decade` | `year // 10 * 10` (e.g., 1995 → 1990s) |
| `rating_category` | `pd.cut()` → Poor / Average / Good / Excellent |

---

## 🏗️ Project Structure

```
bollywood-dashboard/
│
├── app.py                      # Main entry point (navigation + theme)
├── requirements.txt            # Python dependencies
├── README.md                   # This file
│
├── data/
│   ├── bollywood_full.csv      # Main movie dataset (from Kaggle)
│   └── bollywood_crew.csv      # Directors & writers (from Kaggle)
│
├── images/                     # Optional banner/logo images
│   └── bollywood_banner.jpg
│
└── scripts/
    ├── __init__.py             # Package marker
    ├── data_loader.py          # Load, merge, clean data
    ├── page_home.py            # Landing page with project info
    ├── page_overview.py        # Overview dashboard (KPIs + 5 charts)
    ├── page_genre.py           # Genre analysis (4 charts)
    ├── page_rating.py          # Rating analysis (4 charts)
    ├── page_people.py          # Actor & director analysis (4 charts)
    ├── page_trends.py          # Time-based trends (4 charts)
    ├── page_advanced.py        # Heatmap, violin plot, top 10 (4 charts)
    └── page_predictor.py       # Simple ML predictor (Random Forest)
```

### Architecture

```
app.py
  ├── Loads data via data_loader.py (cached with @st.cache_data)
  ├── Creates sidebar navigation (st.sidebar.radio)
  ├── Routes to page functions via if/elif
  │
  ├── render_home(df)           → page_home.py
  ├── render_overview(df)       → page_overview.py
  ├── render_genre(df)          → page_genre.py
  ├── render_rating(df)         → page_rating.py
  ├── render_people(df)         → page_people.py
  ├── render_trends(df)         → page_trends.py
  ├── render_advanced(df)       → page_advanced.py
  └── render_predictor(df)      → page_predictor.py
```

Each page is a **separate Python file** with **one function** that takes the dataframe and creates all charts for that page. This modular design makes the code easy to read, debug, and extend.

---

## 📄 Dashboard Pages

### 🏠 Home Page
Project objective, dataset description, key column overview, and summary KPIs.

### 📊 Overview Dashboard
- **Filters:** Year range slider, genre dropdown
- **KPIs:** Total movies, avg rating, avg runtime, director count
- **Charts:** Movies per year (line), top 10 genres (bar), rating distribution (histogram), top 10 directors (bar), rating category breakdown (pie)

### 🎭 Genre Analysis
- **KPIs:** Total genres, most common genre, highest rated genre
- **Charts:** Genre frequency (bar), average rating by genre (color-coded bar), genre trend over decades (multi-line), average runtime by genre (horizontal bar)

### ⭐ Rating Analysis
- **KPIs:** Mean, median, standard deviation, rated movie count
- **Charts:** Rating histogram with mean/median lines, box plot by category, rating vs votes scatter plot with correlation, average rating over years with reference line

### 🎬 Actor & Director Analysis
- **Charts:** Most prolific directors (bar), highest rated directors with min 3 movie filter (bar), most frequent lead actors (bar), highest rated actors with min 3 movie filter (bar)

### 📅 Time-Based Trends
- **Charts:** Annual production (area), movies by decade (bar), average rating by decade (color-coded bar), average runtime by decade (line)

### 🔬 Advanced Insights
- **Charts:** Genre × decade heatmap (crosstab), violin plot of ratings by genre, top 10 highest rated movies (bar), descriptive statistics table

### 🤖 Rating Predictor (ML)
- **Model:** Random Forest Classifier (100 trees, max_depth=6)
- **Input:** Genre, runtime, release year
- **Output:** High rating (≥ 6.0) or Low rating (< 6.0) with probability
- **Feature importance** chart showing which input matters most

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python 3.x** | Programming language |
| **Streamlit** | Web dashboard framework |
| **Pandas** | Data loading, cleaning, groupby, aggregation |
| **NumPy** | Numerical operations |
| **Plotly Express** | Interactive charts (bar, line, pie, scatter, histogram, heatmap, violin, box) |
| **Scikit-learn** | Random Forest classifier, LabelEncoder, train_test_split |

---

## 🚀 Setup & Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/bollywood-dashboard.git
cd bollywood-dashboard

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Download dataset from Kaggle
# Go to: https://www.kaggle.com/datasets/pncnmnp/the-indian-movie-database
# Download ZIP, extract, copy these files into data/ folder:
#   - 1950-2019/bollywood_full.csv
#   - 1950-2019/bollywood_crew.csv

# 6. Run the app
streamlit run app.py
```

The dashboard will open at `http://localhost:8501`

---

## 📦 Requirements

```
streamlit>=1.30.0
pandas>=2.0.0
numpy>=1.24.0
scikit-learn>=1.3.0
plotly>=5.18.0
```

---

## 🔑 Key Technical Concepts

### Data Pipeline
```
bollywood_full.csv + bollywood_crew.csv
        │
        ▼
  pd.merge(on='imdb_id')     ← Joins two tables
        │
        ▼
  Column renaming             ← year_of_release → year, imdb_rating → rating
        │
        ▼
  str.split('|').str[0]       ← Extracts primary genre, lead actor, director
        │
        ▼
  pd.cut() for categories     ← rating → Poor/Average/Good/Excellent
        │
        ▼
  Clean DataFrame (df)        ← Passed to all page functions
```

### Filter Pattern
```python
# Every filter follows this pattern:
selected = st.sidebar.selectbox('Label', options)
if selected != 'All':
    df = df[df['column'] == selected]
# All charts below automatically use the filtered df
```

### Chart Pattern
```python
# Every chart follows this pattern:
data = df.groupby('column')['value'].count()   # Prepare data
fig = px.bar(data, x='column', y='value')       # Create chart
st.plotly_chart(fig, use_container_width=True)   # Display chart
```

### Caching
```python
@st.cache_data       # For data loading (runs once)
@st.cache_resource   # For ML model training (runs once)
```

---

## 📈 Statistical Methods Used

| Method | Where Used | Purpose |
|---|---|---|
| Frequency distribution | Genre, director, actor counts | Identify most common categories |
| Measures of central tendency | Mean, median of ratings | Understand typical values |
| Standard deviation | Rating analysis page | Measure spread of data |
| Grouped aggregation | groupby + mean/count | Compare metrics across categories |
| Cross-tabulation | Genre × decade heatmap | Analyze two categorical variables |
| Correlation analysis | Rating vs votes scatter | Measure linear relationship |
| Box plot / IQR | Rating by category | Visualize distribution and outliers |
| Binning (pd.cut) | Rating categories | Convert continuous to categorical |
| Classification (Random Forest) | Rating predictor | Predict High vs Low rating |

---

## 🤖 Machine Learning Details

| Parameter | Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of trees | 100 |
| Max depth | 6 |
| Train/test split | 80% / 20% |
| Target variable | High (rating ≥ 6) vs Low (rating < 6) |
| Features | genre (encoded), runtime, year |
| Encoding | LabelEncoder for genre |

The ML component is intentionally kept simple for educational purposes. The focus is on demonstrating the workflow: encode → split → train → evaluate → predict.

---

## 📁 How to Add a New Page

1. Create `scripts/page_newpage.py` with a `render_newpage(df)` function
2. Add `from scripts.page_newpage import render_newpage` in `app.py`
3. Add `'New Page'` to the `st.sidebar.radio()` list in `app.py`
4. Add `elif page == 'New Page': render_newpage(df)` to the routing block

---

## 🌐 Deployment

This app is deployed on [Streamlit Cloud](https://share.streamlit.io):

1. Push code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Select repository → Main file: `app.py` → Deploy

---

## 📝 License

This project is for **educational and academic purposes** only. The dataset is sourced from [Kaggle](https://www.kaggle.com/datasets/pncnmnp/the-indian-movie-database) and is used under its respective license.

---

## 👤 Author

**OMKAR NAVLE**
- Course: M.Sc Statistics and Data Science
- Institution: NMIMS Nilkamal School of Mathematics, Applied Statistics & Analytics

---

*Built with ❤️ using Python and Streamlit*
