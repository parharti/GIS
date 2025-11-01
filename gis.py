# app.py  –  Prisha Sharma | GIS + ML Portfolio
import streamlit as st
from PIL import Image

# ----------  PAGE CONFIG  ----------
st.set_page_config(
    page_title="Prisha Sharma | GeoAI Portfolio",
    page_icon="🛰️",
    layout="wide"
)

# ----------  HEADER  ----------
st.title("🛰️ Prisha Sharma")
st.markdown("""
**Final-year Computer Engineering student | Thapar University (2026)**  
📍 India  📫 [prishasharma4553@gmail.com](mailto:prishasharma4553@gmail.com)  
[LinkedIn](https://linkedin.com/in/prisha-sharma-788269258) | 
[GitHub](https://github.com/parharti)
""")

st.markdown("---")

# ----------  SUMMARY  ----------
st.header("Summary")
st.write("""
Computer Engineering student specializing in machine learning and geospatial data processing.  
Experienced at **ISRO (SAC & NRSC)** and **C4GT**, focusing on remote sensing, 
satellite data analysis, and AI for public-sector applications.
""")

# ----------  SKILLS  ----------
st.header("Skills")
cols = st.columns(3)
cols[0].markdown("- **Languages:** C, C++, Python, R, Java\n- **ML/DL:** PyTorch, TensorFlow, CNNs, Transformers")
cols[1].markdown("- **Geospatial Tools:** QGIS, PostGIS, GeoPandas, Rasterio, GDAL, GEE, Leaflet")
cols[2].markdown("- **Frameworks:** Flask, FastAPI, Rasa\n- **Dev Tools:** Git, Docker, VS Code")

st.markdown("---")

# ----------  PROJECTS / EXPERIENCE  ----------
st.header("Projects & Experience")

with st.expander("🌦️ Lightning Prediction System (ISRO – RRSC North)"):
    st.write("""
    - Built a **geo-spatial risk monitoring pipeline** with PostgreSQL/PostGIS and ML-based anomaly detection.  
    - Trained a **Random Forest model** on **NASA MERRA-2** and **ISRO LDS** datasets (89.3 % accuracy).  
    - Visualized results through GeoJSON grids over Bihar, Patna, and West Bengal.  
    - Published paper: *Assessment of Remote-Sensing Data for Near Real-Time Lightning Event Analysis*.
    """)

with st.expander("🛰️ INSAT Data Compression (ISRO – SAC)"):
    st.write("""
    - Applied signal processing and statistical modelling to compress INSAT satellite imagery using DPCM.  
    - Reduced entropy from 7.20 → 2.70 bits/pixel (≈60 % efficiency gain).  
    - Strengthened understanding of scientific data compression and telemetry formats.
    """)

with st.expander("🤖 C4GT 2025 – MedPlat (Open Source)"):
    st.write("""
    - Designed a **multilingual Rasa chatbot** supporting 22 Indian languages using SarvamAI API.  
    - Automated intent refinement and data optimization loops → accuracy 95 %, manual updates −60 %.
    """)

with st.expander("🌑 Moon OHRC Image Enhancement"):
    st.write("""
    - Enhanced lunar imagery using Wavelets, CLAHE & Gaussian filters → SNR −8 → 14 dB.  
    - Demonstrated image-processing skills for scientific remote-sensing applications.
    """)

with st.expander("🌪️ Cyclone Visualization Pipeline"):
    st.write("""
    - Processed 40-year IMD cyclone-track data with PostGIS and visualized real-time cones via Leaflet + React frontend.
    """)

st.markdown("---")

# ----------  RESEARCH  ----------
st.header("Research & Publications")
st.markdown("""
- *Integration of MERRA-2 and LDS Data for Lightning Event Prediction* — Published paper on spatial ML for atmospheric event forecasting.  
- *Moon OHRC Image Enhancement* — Improved lunar image SNR using advanced filters.  
""")

# ----------  EDUCATION  ----------
st.header("Education")
st.write("""
**Thapar Institute of Engineering & Technology (TIET)** — B.Tech in Computer Engineering (2022 – 2026)  
**CGPA:** 8.35 / 10
""")

# ----------  ACHIEVEMENTS  ----------
st.header("Achievements")
st.markdown("""
- Finalist — **Bhartiya Antariksh Hackathon** (Top 30 / 34 000)  
- Finalist — **Space India Festival Hackathon** (Top 50 / 4 000)  
- Top 2 % Selection (90 / 4 200) in **C4GT Program**
""")

# ----------  FOOTER  ----------
st.markdown("---")
st.caption("© 2025 Prisha Sharma · GIS | Remote Sensing | Machine Learning")
