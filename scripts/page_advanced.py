import streamlit as st
import pandas as pd
import plotly.express as px

def render_advanced(df):
    st.title('Advanced Insights')

    # Chart 1: Heatmap
    if 'genre' in df.columns and 'decade' in df.columns:
        st.subheader('Genre Popularity by Decade (Heatmap)')
        top8 = df['genre'].value_counts().head(8).index
        filtered = df[df['genre'].isin(top8)]
        cross = pd.crosstab(filtered['decade'], filtered['genre'])
        fig1 = px.imshow(cross, text_auto=True, color_continuous_scale='Purples',
            labels=dict(x='Genre', y='Decade', color='Movies'))
        fig1.update_layout(height=450)
        st.plotly_chart(fig1, use_container_width=True)
        st.markdown('**Interpretation:** Darker cells = more movies. Shows genre shifts over time.')

    st.markdown('---')

    # Chart 2: Violin Plot
    if 'genre' in df.columns and 'rating' in df.columns:
        st.subheader('Rating Spread by Genre (Violin Plot)')
        top5 = df['genre'].value_counts().head(5).index
        vdf = df[df['genre'].isin(top5)].dropna(subset=['rating'])
        if len(vdf) > 0:
            fig2 = px.violin(vdf, x='genre', y='rating', color='genre', box=True, points='outliers')
            fig2.update_layout(height=450, showlegend=False)
            st.plotly_chart(fig2, use_container_width=True)
            st.markdown('**Interpretation:** Wider sections = more movies at that rating level.')

    st.markdown('---')

    # Chart 3: Top 10 Movies
    if 'rating' in df.columns and 'title' in df.columns:
        st.subheader('Top 10 Highest Rated Bollywood Movies')
        top10 = df.dropna(subset=['rating']).nlargest(10, 'rating')
        fig3 = px.bar(top10, y='title', x='rating', orientation='h', text='rating',
            color_discrete_sequence=['#FF8F00'])
        fig3.update_layout(height=420, yaxis={'categoryorder': 'total ascending'})
        st.plotly_chart(fig3, use_container_width=True)
        st.markdown('**Interpretation:** The gold standard of Bollywood cinema.')

    st.markdown('---')

    # Chart 4: Summary Statistics
    st.subheader('Descriptive Statistics')
    nums = [c for c in ['rating', 'votes', 'runtime', 'year'] if c in df.columns]
    if nums:
        st.dataframe(df[nums].describe().round(2).T, use_container_width=True)
        st.markdown('**Interpretation:** Standard statistical summary — count, mean, std, min, quartiles, max.')
