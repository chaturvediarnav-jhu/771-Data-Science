# Streamlit App for Bike Collision Index
# Arnav Chaturvedi
import streamlit as st
import pandas as pd
import numpy as np
import geopandas as gpd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.colors import TwoSlopeNorm
from pathlib import Path

# Load data sets
BASE_DIR = Path(__file__).resolve().parent
@st.cache_data
def load_data():
    df_risk=pd.read_csv(BASE_DIR/"cycling_risk_index.csv")
    df_crash_clean=pd.read_csv(BASE_DIR/"cycling_collisions_clean.csv")
    df_sensitivity=pd.read_csv(BASE_DIR/"counter_sensitivity.csv",dtype={"excluded_counter": str})
    gdf_bouroughs=gpd.read_file( BASE_DIR/ "nyc_borough_boundaries.geojson")
    return df_risk,df_crash_clean,gdf_bouroughs,df_sensitivity
df_risk, df_crash_clean, gdf_boroughs, df_sensitivity = load_data()

st.set_page_config(page_title="NYC Bicycle Collision Risk", layout="wide")
st.title("NYC Bicycle Collision Risk")
st.subheader("Explore historical bicycle collision frequency and risk patterns across different days, times, and locations in NYC. Open the sidebar to adjust the controls.")

# Build controls
weekday_order = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]

st.sidebar.header("Map_Controls")
selected_day=st.sidebar.selectbox("Select day",options=weekday_order,index=0)
selected_hour=st.sidebar.slider("Select hour of day",min_value=0,max_value=23,value=12,step=1)
selected_metric = st.sidebar.radio("Do you want to see risk or collision frequency?",options=["Collision Frequency","Risk Index"])
if selected_metric == "Collision Frequency": 
    metric = "collision_frequency"
else:
    metric = "risk_index"
# Filter data set based on selections
selected_data=df_risk[(df_risk["weekday"] == selected_day) &  (df_risk["hour"] == selected_hour)].copy()

# Build in map
map_data = gdf_boroughs.copy()
map_data["borough"] = map_data["boroname"].str.upper()
map_data[metric] = map_data["borough"].map(selected_data.set_index("borough")[metric])

fig,ax = plt.subplots(figsize=(8,5))
# Plot risk index
if metric == "risk_index":
    norm = TwoSlopeNorm(vmin=0,vcenter=1,vmax=df_risk["risk_index"].max())
    map_data.plot(column=metric,cmap="RdYlGn_r",norm=norm,edgecolor="black",linewidth=0.8,legend=True,legend_kwds={
            "label": "Collision Index"},ax=ax)
    metric_title = "Risk Index"

else:
    map_data.plot(column=metric,cmap="YlOrRd",vmin=0,vmax=df_risk["collision_frequency"].max(),edgecolor="black",
                  linewidth=0.8,legend=True,legend_kwds={
                      "label": "Collision Index"},ax=ax)
    metric_title = "Average Bicycle Collision Frequency"


ax.set_title(f"{metric_title}\n" f"{selected_day} {selected_hour:02d}:00")
ax.set_axis_off()
plt.tight_layout()
left, center, right = st.columns([1, 3, 1])
with center:
    st.pyplot(fig, bbox_inches="tight", pad_inches=0.1)
plt.close(fig)

# Make comparison table 
st.subheader("Borough Comparison")
comparison_table=selected_data[["borough","collision_count","collision_frequency","risk_index","number_of_counters"]].copy()
comparison_table["borough"]=(comparison_table["borough"].str.title())
comparison_table=comparison_table.sort_values(by=metric,ascending=False)
comparison_table["risk_index"]=(comparison_table["risk_index"].round(2))

# Rename for display
comparison_table=comparison_table.rename(columns={"borough":"Borough","collision_count": "Total Collisions","collision_frequency": "Average Hourly Collisions", "risk_index": "Risk Index", "number_of_counters": "Bicycle Traffic Counters"})

st.dataframe(comparison_table,hide_index=True,use_container_width=True)

st.caption("Total collisions represent recoded incidents during selected day and hour between 2021 and 2025. Risk index is relative to the cycling collision and traffic baseline.")

# Build hourly comparison graph
st.subheader("Hourly Collision Patterns")
daily_data=df_risk[df_risk["weekday"]==selected_day]
hourly_plot=daily_data.pivot(index="hour",columns="borough",values=metric)

fig,ax=plt.subplots(figsize=(12,5))
hourly_plot.plot(ax=ax,marker="o")
# Highlight selected hour
ax.axvline(x=selected_hour,color="black",linestyle="--",alpha=0.6,label="Selected Hour")

if metric == "risk_index":
    ax.axhline(y=1,color="gray",linestyle=":",label="Proportional Baseline")

    ax.set_ylabel("Risk Index")

else:
    ax.set_ylabel("Average Hourly Collisions")

ax.set_title(f"Bicycle Collision Patterns — {selected_day}")
ax.set_xlabel("Hour of Day")
ax.set_xticks(range(24))
ax.set_ylim(bottom=0)
ax.grid(alpha=0.3)
ax.legend(title="Borough")
plt.tight_layout()
st.pyplot(fig)
plt.close(fig)

# Explain interpretation of the collision index
st.subheader("Understanding the Results")

st.markdown("""
- **Collision Frequency:** Average number of reported bicycle
  collisions during the selected weekday and hour.
- **Risk Index:** Collision frequency relative
  to estimated cycling activity within each borough.

An index of:

- **Less than 1:** Disproportionately low collision frequency.
- **Equal to 1:** Collision frequency proportional to cycling activity.
- **Greater than 1:** Disproportionately high collision frequency.
""")

# Data sources
with st.expander("Data Sources"):
    st.markdown("""
    All datasets were obtained from NYC Open Data.

    - [Motor Vehicle Collisions - Person](https://data.cityofnewyork.us/d/f55k-p6yu)
    - [Motor Vehicle Collisions - Crashes](https://data.cityofnewyork.us/d/h9gi-nx95)
    - [Bicycle Counter Locations](https://data.cityofnewyork.us/d/smn3-rzf9)
    - [Historical Bicycle Counts](https://data.cityofnewyork.us/d/uczf-rk3c)
    - [NYC Borough Boundaries](https://data.cityofnewyork.us/d/gthc-hcne)
    """)