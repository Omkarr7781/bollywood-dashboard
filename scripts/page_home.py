import streamlit as st
import os

def render_home(df):
    st.title('Bollywood Movies Analytics Dashboard')
    st.markdown('*Analyzing 70 years of Bollywood cinema using TIMDB dataset*')

    if os.path.exists('images/bollywood_banner.jpg'):
        st.image('images/bollywood_banner.jpg', use_container_width=True)

    st.markdown('---')

    st.header('Project Objective')
    st.markdown('''
    This dashboard uses **Exploratory Data Analysis (EDA)** and **statistical
    methods** to analyze Bollywood movies from 1950 to 2019. We explore:
    - Genre distribution and popularity trends
    - How movie ratings vary across genres and decades
    - Top directors and actors by quantity and quality
    - Time-based trends in Indian cinema
    - A simple ML model to predict rating categories
    ''')

    st.markdown('---')

    st.header('About the Dataset')
    rated = df['rating'].notna().sum()
    st.markdown(f'''
    **Source:** TIMDB (The Indian Movie Database) via Kaggle

    - **{len(df):,}** total movies
    - **{rated:,}** movies with IMDb ratings
    - **{int(df['year'].min())}** to **{int(df['year'].max())}** (year range)
    - **{df['genre'].nunique()}** unique primary genres
    ''')

    st.markdown('---')

    st.header('Key Columns Used')
    col1, col2 = st.columns(2)
    with col1:
        st.markdown('''
        - **title** — Movie name
        - **year** — Release year
        - **genre** — Primary genre
        - **rating** — IMDb rating (0-10)
        - **votes** — Number of IMDb votes
        ''')
    with col2:
        st.markdown('''
        - **runtime** — Duration in minutes
        - **director** — Primary director
        - **lead_actor** — Lead actor
        - **decade** — Derived from year
        - **rating_category** — Poor/Average/Good/Excellent
        ''')