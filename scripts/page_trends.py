import streamlit as st
import pandas as pd
import plotly.express as px

def render_trends(df):
    st.title('Time-Based Trends')

    # Chart 1: Production Volume
    st.subheader('Annual Movie Production')
    y = df.groupby('year')['title'].count().reset_index()
    y.columns = ['Year', 'Movies']
    fig1 = px.area(y, x='Year', y='Movies', color_discrete_sequence=['#6A1B9A'])
    fig1.update_layout(height=400)
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('**Interpretation:** Shows production growth over 70 years.')

    st.markdown('---')

    # Chart 2: Decade
    st.subheader('Movies by Decade')
    dec = df['decade'].value_counts().sort_index().reset_index()
    dec.columns = ['Decade', 'Movies']
    fig2 = px.bar(dec, x='Decade', y='Movies', color_discrete_sequence=['#FF8F00'], text='Movies')
    fig2.update_layout(height=400)
    fig2.update_traces(textposition='outside')
    st.plotly_chart(fig2, use_container_width=True)
    peak = dec.loc[dec['Movies'].idxmax()]
    st.markdown(f'**Interpretation:** The **{peak["Decade"]}** had the highest output ({int(peak["Movies"])} movies).')

    st.markdown('---')

    # Chart 3: Avg Rating by Decade
    st.subheader('Average Rating by Decade')
    dr = df.dropna(subset=['rating']).groupby('decade')['rating'].mean().sort_index().reset_index()
    dr.columns = ['Decade', 'Avg Rating']
    dr['Avg Rating'] = dr['Avg Rating'].round(2)
    fig3 = px.bar(dr, x='Decade', y='Avg Rating', text='Avg Rating',
        color='Avg Rating', color_continuous_scale=[[0, '#C62828'], [0.5, '#FF8F00'], [1, '#2E7D32']])
    fig3.update_layout(height=400, coloraxis_showscale=False)
    st.plotly_chart(fig3, use_container_width=True)
    st.markdown('**Interpretation:** Older decades may show higher ratings due to survivorship bias.')

    st.markdown('---')

    # Chart 4: Runtime Trend
    if 'runtime' in df.columns:
        st.subheader('Average Runtime by Decade')
        rt = df.dropna(subset=['runtime']).groupby('decade')['runtime'].mean().sort_index().reset_index()
        rt.columns = ['Decade', 'Avg Runtime']
        rt['Avg Runtime'] = rt['Avg Runtime'].round(0)
        fig4 = px.line(rt, x='Decade', y='Avg Runtime', markers=True,
            color_discrete_sequence=['#6A1B9A'])
        fig4.update_layout(height=380)
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown('**Interpretation:** Runtimes have gradually decreased in recent decades.')
