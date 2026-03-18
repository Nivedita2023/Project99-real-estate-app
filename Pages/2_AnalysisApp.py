import streamlit as st
import pandas as pd
import plotly.express as px
import pickle
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import seaborn as sns

st.set_page_config(page_title="Analytics")

st.title('Analytics')

new_df = pd.read_csv(r"D:\Nivedita Ranjan\official notes\Projects\ML Capstone project 1\Project99-real-estate-app\data_viz1.csv")
feature_text = pickle.load(open(r'D:\Nivedita Ranjan\official notes\Projects\ML Capstone project 1\Project99-real-estate-app\feature_text.pkl','rb'))

group_df = new_df.groupby('sector').mean(numeric_only=True)[['price','price_per_sqft','built_up_area','latitude','longitude']]

st.header('Sector Price per Sqft Geomap')

fig = px.scatter_mapbox(
    group_df,
    lat="latitude",
    lon="longitude",
    color="price_per_sqft",
    size="built_up_area",
    color_continuous_scale=px.colors.cyclical.IceFire,
    zoom=10,
    hover_name=group_df.index,
    size_max=35,
    mapbox_style="carto-positron",
    width=1200,
    height=700
)


st.plotly_chart(fig, use_container_width=True)

st.header('Feature WordCloud')

wordcloud = WordCloud(width = 800, height = 800, background_color='white', stopwords = set(['s']), min_font_size = 10).generate(feature_text)

fig, ax = plt.subplots(figsize = (8,8))

ax.imshow(wordcloud, interpolation='bilinear')
ax.axis("off")

st.pyplot(fig)
plt.close(fig)

st.header('Area Vs Price')

property_type = st.selectbox('Select Property Type',['flat','house'])

if property_type == 'house':
    fig1 = px.scatter(new_df[new_df['property_type'] == 'house'], x="built_up_area", y='price', color="bedRoom", title="Area Vs Price")
    
    st.plotly_chart(fig1, use_container_width=True)

else:
    fig1 = px.scatter(new_df[new_df['property_type'] == 'flat'], x="built_up_area", y="price", color="bedRoom",title="Area Vs Price")

    st.plotly_chart(fig1, use_container_width=True)

st.header('BHK Pie Chart')

sector_options = new_df['sector'].unique().tolist()
sector_options.insert(0,'overall')

selected_sector = st.selectbox('select sector', sector_options)

if selected_sector == "overall":

    fig2 = px.pie(new_df, names="bedRoom")

    st.plotly_chart(fig2, use_container_width=True)

else:
    fig2 = px.pie(new_df[new_df['sector'] == selected_sector], names="bedRoom")

    st.plotly_chart(fig2, use_container_width=True)

st.header("Side by side BHK price comparision")

fig3 = px.box(new_df[new_df['bedRoom'] <= 4], x="bedRoom", y="price", title="BHK Price Range")

st.plotly_chart(fig3, use_container_width=True)

st.header('Side by side Distplot for property type')

fig3, ax = plt.subplots(figsize=(10,4))
sns.kdeplot(new_df[new_df['property_type'] == 'house']['price'], label='house',ax=ax)
sns.kdeplot(new_df[new_df['property_type'] == 'flat']['price'], label='flat',ax=ax)
plt.legend()
st.pyplot(fig3)
plt.close(fig3)