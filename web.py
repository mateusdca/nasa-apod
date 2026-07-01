import streamlit as st
import requests


api_key = "jXcza9YjTjladzNzGhe0i332auPBDrfwoCibO1St"
url =("https://api.nasa.gov/planetary/apod?"
      f"api_key={api_key}")

response = requests.get(url)

content = response.json()

st.title(content["title"])
st.image(content["hdurl"], caption=content["date"])
st.write(content["explanation"])


