import streamlit as st
import pandas as pd
import plotly.express as px

def render_people(df):
    st.title('Actor & Director Analysis')

    # DIRECTORS
    if 'director' in df.columns:
        st.header('Director Analysis')

        st.subheader('Most Prolific Directors (Top 15)')
        dirs = df['director'].dropna().value_counts().head(15).reset_index()
        dirs.columns = ['Director', 'Movies']
        fig1 = px.bar(dirs, y='Director', x='Movies', orientation='h',
            color='Movies', color_continuous_scale='Purples', text='Movies')
        fig1.update_layout(height=500, coloraxis_showscale=False)
        st.plotly_chart(fig1, use_container_width=True)
        st.markdown(f'**Interpretation:** **{dirs.iloc[0]["Director"]}** directed the most movies ({dirs.iloc[0]["Movies"]}).')

        st.markdown('---')

        st.subheader('Highest Rated Directors (min 3 movies)')
        ds = df.dropna(subset=['rating', 'director']).groupby('director').agg(
            Movies=('title', 'count'), Avg_Rating=('rating', 'mean')
        ).reset_index()
        ds = ds[ds['Movies'] >= 3].sort_values('Avg_Rating', ascending=False).head(15)
        ds['Avg_Rating'] = ds['Avg_Rating'].round(2)
        fig2 = px.bar(ds, y='director', x='Avg_Rating', orientation='h', text='Avg_Rating',
            color='Avg_Rating', color_continuous_scale=[[0, '#FF8F00'], [1, '#2E7D32']])
        fig2.update_layout(height=500, coloraxis_showscale=False)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('**Interpretation:** Min 3 movies ensures statistical reliability.')

    st.markdown('---')

    # ACTORS
    if 'lead_actor' in df.columns:
        st.header('Lead Actor Analysis')

        st.subheader('Most Frequent Lead Actors (Top 15)')
        acts = df['lead_actor'].dropna().value_counts().head(15).reset_index()
        acts.columns = ['Actor', 'Movies']
        fig3 = px.bar(acts, y='Actor', x='Movies', orientation='h',
            color_discrete_sequence=['#FF8F00'], text='Movies')
        fig3.update_layout(height=500)
        st.plotly_chart(fig3, use_container_width=True)
        st.markdown(f'**Interpretation:** **{acts.iloc[0]["Actor"]}** has the most lead roles ({acts.iloc[0]["Movies"]}).')

        st.markdown('---')

        st.subheader('Highest Rated Lead Actors (min 3 movies)')
        acs = df.dropna(subset=['rating', 'lead_actor']).groupby('lead_actor').agg(
            Movies=('title', 'count'), Avg=('rating', 'mean')
        ).reset_index()
        acs = acs[acs['Movies'] >= 3].sort_values('Avg', ascending=False).head(15)
        acs['Avg'] = acs['Avg'].round(2)
        fig4 = px.bar(acs, y='lead_actor', x='Avg', orientation='h', text='Avg',
            color_discrete_sequence=['#6A1B9A'])
        fig4.update_layout(height=500)
        st.plotly_chart(fig4, use_container_width=True)
        st.markdown('**Interpretation:** Actors with high-rated films may choose scripts more carefully.')
