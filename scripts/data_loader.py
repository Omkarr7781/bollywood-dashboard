# =============================================
# DATA LOADER for Bollywood Dataset
# Clean, Simple, Viva-Friendly Version
# =============================================

import pandas as pd
import numpy as np

def load_data():
    # --- Step 1: Load datasets ---
    df = pd.read_csv('data/bollywood_full.csv')
    crew = pd.read_csv('data/bollywood_crew.csv')

    # --- Step 2: Merge (add directors) ---
    df = df.merge(crew[['imdb_id', 'directors']], on='imdb_id', how='left')

    # --- Step 3: Rename columns (IMPORTANT FIX) ---
    df = df.rename(columns={
        'year_of_release': 'year',
        'imdb_rating': 'rating',
        'imdb_votes': 'votes',
        'directors': 'director',
        'original_title': 'title'   # ✅ FIXED HERE
    })

    # --- Step 4: Clean year ---
    df['year'] = pd.to_numeric(df['year'], errors='coerce')
    df = df[df['year'].between(1950, 2019)]
    df['year'] = df['year'].astype(int)

    # Create decade column
    df['decade'] = (df['year'] // 10 * 10).astype(str) + 's'

    # --- Step 5: Clean rating ---
    df['rating'] = pd.to_numeric(df['rating'], errors='coerce')

    # --- Step 6: Clean votes ---
    df['votes'] = pd.to_numeric(
        df['votes'].astype(str).str.replace(',', ''),
        errors='coerce'
    )

    # --- Step 7: Clean runtime ---
    df['runtime'] = pd.to_numeric(df['runtime'], errors='coerce')

    # --- Step 8: Extract primary genre ---
    if 'genres' in df.columns:
        df['genre'] = df['genres'].astype(str).str.split('|').str[0]
        df['genre'] = df['genre'].replace('nan', np.nan)

    # --- Step 9: Extract lead actor ---
    if 'actors' in df.columns:
        df['lead_actor'] = df['actors'].astype(str).str.split('|').str[0].str.strip()
        df['lead_actor'] = df['lead_actor'].replace('nan', np.nan)

    # --- Step 10: Clean director ---
    if 'director' in df.columns:
        df['director'] = df['director'].astype(str).str.split('|').str[0].str.strip()
        df['director'] = df['director'].replace('nan', np.nan)

    # --- Step 11: Create rating categories ---
    if 'rating' in df.columns:
        df['rating_category'] = pd.cut(
            df['rating'],
            bins=[0, 4, 6, 8, 10],
            labels=['Poor', 'Average', 'Good', 'Excellent']
        )

    # --- Step 12: Drop rows with missing title ---
    df = df.dropna(subset=['title'])

    # --- Step 13: Drop unnecessary columns ---
    drop_cols = ['is_adult', 'poster_path', 'wiki_link', 'title_x', 'title_y']
    df = df.drop(columns=[c for c in drop_cols if c in df.columns], errors='ignore')

    return df