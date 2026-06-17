import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# PAGE CONFIG
st.set_page_config(
    page_title="Railway Analytics Hub",
    page_icon="🚆",
    layout="wide"
)

# LOAD DATA
df = pd.read_csv("Dataset1.csv")

# CREATE ROUTE TYPE COLUMN
def classify_route(distance):
    if distance < 200:
        return "Short"
    elif distance < 500:
        return "Medium"
    else:
        return "Long"

df['Route_Type'] = df['Distance'].apply(classify_route)

# ---------------- CSS ----------------
st.markdown("""
<style>

/* BACKGROUND */
.stApp {
    background-image:
    linear-gradient(rgba(0,0,0,0.80),
    rgba(0,0,0,0.90)),
    url("railway.png");

    background-size: cover;
    background-position: center;
    background-attachment: fixed;
}

/* SIDEBAR */
section[data-testid="stSidebar"] {
    background: rgba(10,15,30,0.95);
}

/* TITLE */
.title {
    font-size: 55px;
    font-weight: bold;
    color: white;
}

.blue {
    color: #00d4ff;
}

/* GLASS CARD */
.card {
    background: rgba(255,255,255,0.08);

    padding: 25px;

    border-radius: 20px;

    backdrop-filter: blur(10px);

    border: 1px solid rgba(255,255,255,0.08);

    margin-bottom: 25px;
}

/* METRIC CARD */
.metric-card {
    background: rgba(255,255,255,0.08);

    padding: 20px;

    border-radius: 20px;

    text-align: center;

    color: white;
}

/* BUTTON */
.stButton button {

    background: linear-gradient(90deg,#00c6ff,#7b2cff);

    color: white;

    border-radius: 12px;

    border: none;

    padding: 12px 20px;

    width: 100%;
}

/* TEXT */
h1,h2,h3,h4,p,label {
    color: white;
}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------
st.sidebar.title("🚆 Railway Analytics")

menu = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Analytics"]
)

st.sidebar.markdown("---")

st.sidebar.metric(
    "Total Trains",
    len(df['Train_No'].unique())
)

st.sidebar.metric(
    "Stations",
    len(df['Station_Name'].unique())
)

# ---------------- TITLE ----------------
st.markdown("""
<div class='title'>
🚆 Train Schedule Analysis &<br>
<span class='blue'>Route Enquiry System</span>
</div>
""", unsafe_allow_html=True)

st.write("")

# ---------------- SEARCH ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("🔍 Search Trains")

col1, col2 = st.columns(2)

with col1:
    source = st.text_input("Source Station")

with col2:
    destination = st.text_input("Destination Station")

search = st.button("Search Train")

if search:

    source_trains = df[
        df['Station_Name'].str.upper() == source.upper()
    ]

    destination_trains = df[
        df['Station_Name'].str.upper() == destination.upper()
    ]

    common_trains = set(
        source_trains['Train_No']
    ).intersection(
        set(destination_trains['Train_No'])
    )

    if common_trains:

        st.success("Direct Trains Found")

        result = df[
            df['Train_No'].isin(common_trains)
        ][[
            'Train_No',
            'Station_Name',
            'Distance'
        ]].head(20)

        st.dataframe(result)

    else:
        st.error("No Direct Trains Found")

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- METRICS ----------------
m1, m2, m3 = st.columns(3)

with m1:
    st.markdown(f"""
    <div class='metric-card'>
    <h3>Total Trains</h3>
    <h1>{len(df['Train_No'].unique())}</h1>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class='metric-card'>
    <h3>Total Stations</h3>
    <h1>{len(df['Station_Name'].unique())}</h1>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class='metric-card'>
    <h3>Total Records</h3>
    <h1>{len(df)}</h1>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# ---------------- CHARTS ----------------
c1, c2 = st.columns(2)

# BAR CHART
with c1:

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("📊 Top 10 High Traffic Stations")

    high_traffic = (
        df['Station_Name']
        .value_counts()
        .head(10)
    )

    fig1, ax1 = plt.subplots(figsize=(8,5))

    colors = [
        'red','blue','green','orange',
        'purple','pink','cyan',
        'yellow','magenta','lime'
    ]

    high_traffic.plot(
        kind='bar',
        color=colors,
        ax=ax1
    )

    plt.xticks(rotation=45)

    st.pyplot(fig1)

    st.markdown("</div>", unsafe_allow_html=True)

# PIE CHART
with c2:

    st.markdown("<div class='card'>", unsafe_allow_html=True)

    st.subheader("🥧 Route Type Distribution")

    route_counts = df['Route_Type'].value_counts()

    fig2, ax2 = plt.subplots(figsize=(6,6))

    ax2.pie(
        route_counts,
        labels=route_counts.index,
        autopct='%1.1f%%'
    )

    st.pyplot(fig2)

    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- HEATMAP ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("🔥 Cross Tab Heatmap")

cross_tab = pd.crosstab(
    df['Route_Type'],
    df['Station_Name']
)

fig3, ax3 = plt.subplots(figsize=(12,5))

sns.heatmap(
    cross_tab.iloc[:5, :10],
    cmap='coolwarm',
    ax=ax3
)

st.pyplot(fig3)

st.markdown("</div>", unsafe_allow_html=True)

# ---------------- TABLE ----------------
st.markdown("<div class='card'>", unsafe_allow_html=True)

st.subheader("📋 Route Dataset Preview")

preview = df[[
    'Train_No',
    'Station_Name',
    'Distance'
]].head(20)

st.dataframe(
    preview,
    use_container_width=True
)

st.markdown("</div>", unsafe_allow_html=True)
