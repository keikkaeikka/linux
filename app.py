import streamlit as st
import pandas as pd
import plotly.express as px
import mysql.connector
from streamlit_autorefresh import st_autorefresh
from dotenv import load_dotenv
import os
import requests


load_dotenv()
MYSQL_USER = os.getenv("MYSQL_USER")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD")
MYSQL_DB = os.getenv("MYSQL_DB")
MYSQL_HOST = os.getenv("MYSQL_HOST")

def idiom_section():
    st.header("Acquire wisdom")

    if st.button("Get a piece of wisdom"):
        try:
            url = "https://api.adviceslip.com/advice"
            response = requests.get(url)
            data = response.json()
            advice = data["slip"]["advice"]
            st.success(advice)
        except Exception as e:
            st.error(f"Virhe API-haussa: {e}")

def main():

    #autorefresh 60 sek välein
    st_autorefresh(interval=60000, key="weather_refresh")

    st.title("IMDB Top Movies")

    st.markdown("<meta http-equiv='refresh' content='60'>", unsafe_allow_html=True)

    # --- IMDB SUMMARY ---
    df = pd.read_csv("IMDB Top 250 Movies.csv")
    st.dataframe(df)

    fig = px.scatter(
        df,
        x="year",
        y="rating",
        hover_name="name",
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # --- WEATHER DATA SECTION ---
    st.header("Sää Oulussa")

    conn = mysql.connector.connect(
        host=MYSQL_HOST,
        user=MYSQL_USER,
        password=MYSQL_PASSWORD,
        database=MYSQL_DB
    )

    weather_df = pd.read_sql(
        'SELECT * FROM weather_data ORDER BY timestamp DESC LIMIT 50',
        conn
    )

    conn.close()

    st.dataframe(weather_df)

    idiom_section()

if __name__ == "__main__":
    main()
