import streamlit as st
import requests

st.set_page_config(page_title="News App", page_icon="📰",layout="wide")

st.title("📰 Latest News Headlines")

url = "https://api.rss2json.com/v1/api.json?rss_url=https://feeds.bbci.co.uk/news/rss.xml"

with st.spinner("Fetching latest news..."):

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        
        if "items" in data:

            for item in data["items"][:10]:

                st.markdown(f"### {item["title"]}")
                st.write(item["description"][:150] + "...")
                st.markdown(f"[Read more]({item['link']})")
                st.divider()
        else:
            st.warning("No news items found.")

    else:
        st.error("Failed to fetch data. Check your internet connection or try again later.")

