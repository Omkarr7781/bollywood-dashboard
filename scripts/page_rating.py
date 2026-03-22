import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def render_rating(df):
    st.title('Rating Analysis')

    rdf = df.dropna(subset=['rating'])
    if len(rdf) == 0:
        st.error('No rating data available.')
        return

    # KPIs
    c1, c2, c3, c4 = st.columns(4)
    c1.metric('Mean', f"{rdf['rating'].mean():.2f}")
    c2.metric('Median', f"{rdf['rating'].median():.2f}")
    c3.metric('Std Dev', f"{rdf['rating'].std():.2f}")
    c4.metric('Rated Movies', f'{len(rdf):,}')

    st.markdown('---')

    # Chart 1: Histogram with Mean & Median
    st.subheader('Rating Distribution')
    fig1 = px.histogram(rdf, x='rating', nbins=25, color_discrete_sequence=['#6A1B9A'])
    fig1.add_vline(x=rdf['rating'].mean(), line_dash='dash', line_color='red',
        annotation_text=f"Mean: {rdf['rating'].mean():.2f}")
    fig1.add_vline(x=rdf['rating'].median(), line_dash='dot', line_color='green',
        annotation_text=f"Median: {rdf['rating'].median():.2f}")
    fig1.update_layout(height=420)
    st.plotly_chart(fig1, use_container_width=True)
    st.markdown('**Interpretation:** Red=mean, green=median. When they differ, data is skewed.')

    st.markdown('---')

    # Chart 2: Box Plot
    if 'rating_category' in rdf.columns:
        st.subheader('Box Plot by Rating Category')
        fig2 = px.box(rdf.dropna(subset=['rating_category']),
            x='rating_category', y='rating', color='rating_category')
        fig2.update_layout(height=420, showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)
        st.markdown('**Interpretation:** The box shows the middle 50% (IQR). Line inside = median.')

    st.markdown('---')

    # Chart 3: Rating vs Votes
    if 'votes' in rdf.columns:
        st.subheader('Rating vs Votes')
        scatter_df = rdf.dropna(subset=['votes'])
        if len(scatter_df) > 0:
            fig3 = px.scatter(scatter_df, x='votes', y='rating', opacity=0.4,
                color_discrete_sequence=['#FF8F00'])
            fig3.update_layout(height=420)
            st.plotly_chart(fig3, use_container_width=True)
            corr = scatter_df[['rating', 'votes']].corr().iloc[0, 1]
            st.markdown(f'**Interpretation:** Correlation = **{corr:.3f}**.')

    st.markdown('---')

    # Chart 4: Avg Rating Over Years
    st.subheader('Average Rating Over Years')
    yr_r = rdf.groupby('year')['rating'].mean().reset_index()
    yr_r.columns = ['Year', 'Avg Rating']
    fig4 = px.line(yr_r, x='Year', y='Avg Rating',
        color_discrete_sequence=['#6A1B9A'], markers=True)
    fig4.add_hline(y=rdf['rating'].mean(), line_dash='dash', line_color='red')
    fig4.update_layout(height=400)
    st.plotly_chart(fig4, use_container_width=True)
    st.markdown('**Interpretation:** Years above the red line are above-average quality years.')