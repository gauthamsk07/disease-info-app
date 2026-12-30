import re
import requests
import streamlit as st
import xml.etree.ElementTree as ET

st.title("Disease Information")
name = st.text_input("Enter a disease or condition")

if name:
    r = requests.get("https://wsearch.nlm.nih.gov/ws/query",
                     params={"db": "healthTopics", "term": name, "retmax": 3}, timeout=10)
    r.raise_for_status()
    docs = ET.fromstring(r.content).findall(".//document")
    if not docs:
        st.warning("No results. Check the spelling or try another name.")
    for doc in docs:
        data = {c.get("name"): "".join(c.itertext()) for c in doc.findall("content")}
        st.header(re.sub("<[^>]+>", "", data.get("title", "")))
        st.write(re.sub("<[^>]+>", " ", data.get("FullSummary", "")))
        st.markdown(f"[Source: MedlinePlus]({doc.get('url')})")

st.caption("For information only, not a diagnosis. Please see a doctor.")
