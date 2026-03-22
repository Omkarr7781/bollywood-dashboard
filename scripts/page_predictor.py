import streamlit as st
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import plotly.express as px

@st.cache_resource
def train_model(df):
    data = df.dropna(subset=['rating', 'genre', 'runtime']).copy()
    if len(data) < 100:
        return None, None, None, 0

    data['high_rating'] = (data['rating'] >= 6).astype(int)

    le_genre = LabelEncoder()
    data['genre_code'] = le_genre.fit_transform(data['genre'].fillna('Unknown'))
    data['runtime'] = data['runtime'].fillna(data['runtime'].median())

    feats = ['genre_code', 'runtime']
    if 'year' in data.columns:
        feats.append('year')

    X = data[feats]
    y = data['high_rating']
    X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.2, random_state=42)

    model = RandomForestClassifier(n_estimators=100, max_depth=6, random_state=42)
    model.fit(X_tr, y_tr)
    acc = accuracy_score(y_te, model.predict(X_te))

    return model, le_genre, feats, acc


def render_predictor(df):
    st.title('Movie Rating Predictor')
    st.markdown('Predicts **High Rating (>= 6)** or **Low Rating (< 6)** using Random Forest.')

    with st.spinner('Training model...'):
        model, le_genre, feats, acc = train_model(df)

    if model is None:
        st.error('Not enough data to train the model.')
        return

    st.metric('Model Accuracy', f'{acc:.1%}')
    st.markdown('**How it works:** 100 decision trees each vote. Majority wins.')

    st.markdown('---')

    # Feature Importance
    st.subheader('Feature Importance')
    labels = {'genre_code': 'Genre', 'runtime': 'Runtime', 'year': 'Year'}
    imp = pd.DataFrame({
        'Feature': [labels.get(f, f) for f in feats],
        'Importance': model.feature_importances_
    }).sort_values('Importance', ascending=True)
    fig = px.bar(imp, y='Feature', x='Importance', orientation='h',
        text=imp['Importance'].round(3), color='Importance', color_continuous_scale='Purples')
    fig.update_layout(height=250, coloraxis_showscale=False)
    st.plotly_chart(fig, use_container_width=True)

    st.markdown('---')

    st.subheader('Make a Prediction')
    c1, c2, c3 = st.columns(3)
    g = c1.selectbox('Genre', sorted(le_genre.classes_))
    r = c2.slider('Runtime (min)', 60, 240, 140)
    y_in = c3.slider('Year', 1960, 2019, 2015)

    if st.button('Predict', type='primary'):
        inp = {'genre_code': le_genre.transform([g])[0], 'runtime': r}
        if 'year' in feats:
            inp['year'] = y_in
        prob = model.predict_proba(pd.DataFrame([inp]))[0]
        high = prob[1] * 100 if len(prob) > 1 else 50
        if high > 50:
            st.success(f'HIGH RATING predicted ({high:.1f}% probability)')
        else:
            st.warning(f'LOW RATING predicted (High prob: {high:.1f}%)')