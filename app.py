import streamlit as st

st.set_page_config(page_title='Bollywood Analytics', page_icon='🎬', layout='wide')

# Theme
st.markdown('''
<style>
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #4A148C 0%, #1A237E 100%);
}
section[data-testid="stSidebar"] * { color: #FFFFFF !important; }
div[data-testid="stMetric"] {
    background: linear-gradient(135deg, #4A148C, #1A237E);
    border: 1px solid #FF8F00; border-radius: 10px; padding: 12px;
}
div[data-testid="stMetric"] label { color: #CE93D8 !important; }
div[data-testid="stMetric"] div[data-testid="stMetricValue"] {
    color: #FF8F00 !important; font-weight: 700 !important;
}
h1 { color: #4A148C !important; }
#MainMenu, footer, header { visibility: hidden; }
</style>
''', unsafe_allow_html=True)

from scripts.data_loader import load_data
from scripts.page_home import render_home
from scripts.page_overview import render_overview
from scripts.page_genre import render_genre
from scripts.page_rating import render_rating
from scripts.page_people import render_people
from scripts.page_trends import render_trends
from scripts.page_advanced import render_advanced
from scripts.page_predictor import render_predictor

@st.cache_data
def get_data():
    return load_data()

df = get_data()

st.sidebar.markdown('# 🎬 Bollywood Analytics')
st.sidebar.markdown('---')
page = st.sidebar.radio('Navigate', [
    'Home', 'Overview Dashboard', 'Genre Analysis', 'Rating Analysis',
    'Actor & Director', 'Time Trends', 'Advanced Insights', 'Rating Predictor'])

if page == 'Home':               render_home(df)
elif page == 'Overview Dashboard': render_overview(df)
elif page == 'Genre Analysis':    render_genre(df)
elif page == 'Rating Analysis':   render_rating(df)
elif page == 'Actor & Director':  render_people(df)
elif page == 'Time Trends':       render_trends(df)
elif page == 'Advanced Insights': render_advanced(df)
elif page == 'Rating Predictor':  render_predictor(df)