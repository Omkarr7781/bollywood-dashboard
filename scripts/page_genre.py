import streamlit as st
import pandas as pd
import plotly.express as px

def render_genre(df):
    st.title('Genre Analysis')

    if 'genre' not in df.columns:
        st.error('Genre column not found.')
        return

    # KPIs
    c1, c2, c3 = st.columns(3)
    c1.metric('Total Genres', df['genre'].nunique())
    top_g = df['genre'].value_counts().index[0]
    c2.metric('Most Common', top_g)
    if df['rating'].notna().any():
        best_g = df.dropna(subset=['rating']).groupby('genre')['rating'].mean().idxmax()
        c3.metric('Highest Rated Genre', best_g)

    st.markdown('---')

    # Chart 1: Genre Frequency
    st.subheader('Genre Frequency (Top 15)')
    gc = df['genre'].value_counts().head(15).reset_index()
    gc.columns = ['Genre', 'Count']
    fig1 = px.bar(gc, x='Genre', y='Count', color='Count',
        color_continuous_scale='Purples', text='Count')
    fig1.update_layout(height=420, coloraxis_showscale=False, xaxis_tickangle=-45)
    fig1.update_traces(textposition='outside')
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('**Interpretation:** Drama, Action, and Romance typically dominate Bollywood.')

    st.markdown('---')

    # Chart 2: Avg Rating by Genre
    st.subheader('Average Rating by Genre (Top 15)')
    top15 = df['genre'].value_counts().head(15).index
    gr = df[df['genre'].isin(top15)].dropna(subset=['rating']).groupby('genre')['rating'].mean()
    gr = gr.sort_values().reset_index()
    gr.columns = ['Genre', 'Avg Rating']
    gr['Avg Rating'] = gr['Avg Rating'].round(2)
    fig2 = px.bar(gr, y='Genre', x='Avg Rating', orientation='h', text='Avg Rating',
        color='Avg Rating',
        color_continuous_scale=[[0, '#C62828'], [0.5, '#FF8F00'], [1, '#2E7D32']])
    fig2.update_layout(height=500, coloraxis_showscale=False)
    st.plotly_chart(fig2, use_container_width=True)
    best = gr.iloc[-1]
    worst = gr.iloc[0]
    st.markdown(f'''
    **Interpretation:** **{best["Genre"]}** has the highest avg rating ({best["Avg Rating"]})
    while **{worst["Genre"]}** has the lowest ({worst["Avg Rating"]}).
    ''')

    st.markdown('---')

    # Chart 3: Genre Trend Over Decades
    st.subheader('Genre Trend Over Decades (Top 5)')
    top5 = df['genre'].value_counts().head(5).index
    trend = df[df['genre'].isin(top5)].groupby(['decade', 'genre'])['title'].count()
    trend = trend.reset_index()
    trend.columns = ['Decade', 'Genre', 'Count']
    fig3 = px.line(trend, x='Decade', y='Count', color='Genre', markers=True)
    fig3.update_layout(height=420)
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('**Interpretation:** Shows how genre preferences shifted over decades.')

    st.markdown('---')

    # Chart 4: Avg Runtime by Genre
    if 'runtime' in df.columns:
        st.subheader('Average Runtime by Genre')
        rt = df[df['genre'].isin(top15)].dropna(subset=['runtime']).groupby('genre')['runtime'].mean()
        rt = rt.sort_values().reset_index()
        rt.columns = ['Genre', 'Avg Runtime']
        rt['Avg Runtime'] = rt['Avg Runtime'].round(0)
        fig4 = px.bar(rt, y='Genre', x='Avg Runtime', orientation='h',
            text='Avg Runtime', color_discrete_sequence=['#FF8F00'])
        fig4.update_layout(height=450)
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown('**Interpretation:** Historical and drama genres tend to be longer.')
