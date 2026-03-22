import streamlit as st
import pandas as pd
import plotly.express as px

def render_overview(df):
    st.title('Overview Dashboard')

    # Filters
    st.sidebar.markdown('### Filters')
    yr = sorted(df['year'].dropna().unique())
    year_range = st.sidebar.slider('Year Range',
        int(min(yr)), int(max(yr)), (int(min(yr)), int(max(yr))))
    df = df[(df['year'] >= year_range[0]) & (df['year'] <= year_range[1])]

    genres = ['All'] + sorted(df['genre'].dropna().unique().tolist())
    sel_genre = st.sidebar.selectbox('Genre', genres)
    if sel_genre != 'All':
        df = df[df['genre'] == sel_genre]

    # KPIs
    c1, c2, c3, c4 = st.columns(4)
    c1.metric('Movies', f'{len(df):,}')
    if df['rating'].notna().any():
        c2.metric('Avg Rating', f"{df['rating'].mean():.2f}")
    if df['runtime'].notna().any():
        c3.metric('Avg Runtime', f"{df['runtime'].mean():.0f} min")
    c4.metric('Directors', f"{df['director'].dropna().nunique():,}")

    st.markdown('---')

    # Chart 1: Movies per Year
    st.subheader('Movies Released Per Year')
    yearly = df.groupby('year')['title'].count().reset_index()
    yearly.columns = ['Year', 'Count']
    fig1 = px.line(yearly, x='Year', y='Count',
        color_discrete_sequence=['#6A1B9A'], markers=True)
    fig1.update_layout(height=400)
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('''
    **Interpretation:** Rising trends reflect industry growth.
    Dips may indicate economic events or industry restructuring.
    ''')

    st.markdown('---')

    # Chart 2: Top 10 Genres
    st.subheader('Top 10 Primary Genres')
    gc = df['genre'].value_counts().head(10).reset_index()
    gc.columns = ['Genre', 'Count']
    fig2 = px.bar(gc, x='Genre', y='Count', color='Count',
        color_continuous_scale='Purples', text='Count')
    fig2.update_layout(height=400, coloraxis_showscale=False)
    fig2.update_traces(textposition='outside')
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown(f'''
    **Interpretation:** **{gc.iloc[0]["Genre"]}** is the most common genre
    with {gc.iloc[0]["Count"]:,} movies.
    ''')

    st.markdown('---')

    # Chart 3: Rating Distribution
    st.subheader('IMDb Rating Distribution')
    rated_df = df.dropna(subset=['rating'])
    if len(rated_df) > 0:
        fig3 = px.histogram(rated_df, x='rating', nbins=20,
            color_discrete_sequence=['#FF8F00'])
        fig3.update_layout(height=400)
        st.plotly_chart(fig3, use_container_width=True)
        st.markdown(f'''
        **Interpretation:** The median rating is **{rated_df["rating"].median():.1f}**.
        ''')

    st.markdown('---')

    # Chart 4: Top Directors
    st.subheader('Top 10 Directors by Movie Count')
    dirs = df['director'].dropna().value_counts().head(10).reset_index()
    dirs.columns = ['Director', 'Movies']
    fig4 = px.bar(dirs, y='Director', x='Movies', orientation='h',
        color_discrete_sequence=['#6A1B9A'], text='Movies')
    fig4.update_layout(height=420)
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown(f'''
    **Interpretation:** **{dirs.iloc[0]["Director"]}** directed the most movies
    ({dirs.iloc[0]["Movies"]}).
    ''')

    st.markdown('---')

    # Chart 5: Rating Category Pie
    if 'rating_category' in df.columns:
        st.subheader('Rating Category Breakdown')
        cat = df['rating_category'].value_counts().reset_index()
        cat.columns = ['Category', 'Count']
        fig5 = px.pie(cat, names='Category', values='Count',
            color_discrete_sequence=px.colors.sequential.Purples_r, hole=0.4)
        fig5.update_layout(height=400)
        st.plotly_chart(fig5, use_container_width=True)
        st.markdown('**Interpretation:** Shows what proportion of movies fall into each quality tier.')
