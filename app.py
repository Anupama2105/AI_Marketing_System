import streamlit as st
from ad_copy import generate_ad_copy
from campaign import run_full_simulation
from metrics import calculate_metrics
from integration import get_prediction

st.set_page_config(page_title="AI Marketing Dashboard", layout="wide")

# Inject Custom CSS for a colorful and attractive design
st.markdown("""
<style>
    /* Main Background & Padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    
    /* Elegant Title Styling */
    h1 {
        color: #FF4B4B;
        text-align: center;
        font-weight: 800;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
        margin-bottom: 1.5rem;
    }
    
    /* Subheaders */
    h2, h3, h4 {
        color: #1E3A8A;
        font-weight: 700;
        margin-top: 1rem;
    }
    
    /* Trendy Buttons */
    div.stButton > button {
        background: linear-gradient(90deg, #FF4B4B 0%, #FF7676 100%);
        color: white;
        border-radius: 30px;
        border: none;
        padding: 0.5rem 1rem;
        font-weight: 600;
        box-shadow: 0 4px 10px rgba(255, 75, 75, 0.3);
        transition: all 0.3s ease;
        width: 100%;
    }
    div.stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 15px rgba(255, 75, 75, 0.4);
        color: white;
    }
    
    /* Metric Cards for KPIs */
    div[data-testid="stMetric"] {
        background-color: #ffffff;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.05);
        border-left: 6px solid #1E3A8A;
        transition: transform 0.2s ease;
    }
    div[data-testid="stMetric"]:hover {
        transform: scale(1.02);
    }
    div[data-testid="stMetricValue"] > div {
        color: #1E3A8A;
        font-weight: 900;
        font-size: 2rem;
    }
</style>
""", unsafe_allow_html=True)

st.title("🌟 AI-Powered Digital Marketing Dashboard")

# USER INPUT
st.sidebar.header("Campaign Input")
product = st.sidebar.text_input("Product Name", "Smartphone")
budget = st.sidebar.number_input("Budget ($)", min_value=100, value=1000, step=100)
region = st.sidebar.selectbox("Target Region", ["Global", "North America", "Europe", "Asia"])

# AI INTEGRATION (Person 1 output simulation)
prediction_data = {"budget": budget, "region": region, "product": product}
ai_prediction = get_prediction(prediction_data)

st.subheader("🤖 AI Recommendations")
st.info(ai_prediction["recommendation"])

# AD COPY GENERATION
st.subheader("📝 Generated Ad Copy")
ad_copies = generate_ad_copy(product, budget, region, ai_prediction)

col1, col2 = st.columns(2)
with col1:
    st.markdown("**Option 1**")
    st.write(f"**Headline:** {ad_copies['headlines'][0]}")
    st.write(f"**Description:** {ad_copies['descriptions'][0]}")
    st.button(ad_copies['ctas'][0], key="btn1")
with col2:
    st.markdown("**Option 2**")
    st.write(f"**Headline:** {ad_copies['headlines'][1]}")
    st.write(f"**Description:** {ad_copies['descriptions'][1]}")
    st.button(ad_copies['ctas'][1], key="btn2")

# CAMPAIGN SIMULATION & PERFORMANCE TRACKING
st.subheader("📊 Campaign Simulation & Performance")
if st.button("🚀 Run Campaign Simulation"):
    simulation_results = run_full_simulation(budget, region, ai_prediction["adjustment"])
    
    st.write("### Platform Performance")
    
    # Iterate through each simulated campaign branch (Meta, Google, Retargeting)
    for platform, data in simulation_results.items():
        st.markdown(f"#### {platform}")
        # Show campaign metrics
        col_m1, col_m2, col_m3, col_m4 = st.columns(4)
        col_m1.metric("Impressions", f"{data['impressions']:,}")
        col_m2.metric("Clicks", f"{data['clicks']:,}")
        col_m3.metric("Conversions", f"{data['conversions']:,}")
        col_m4.metric("Cost ($)", f"${data['cost']:,}")
        
        # Performance Tracking calculations (from metrics.py)
        if data['impressions'] > 0:
            metrics = calculate_metrics(data)
            col_p1, col_p2, col_p3 = st.columns(3)
            col_p1.metric("CTR", f"{metrics['CTR']:.2%}")
            col_p2.metric("CPC", f"${metrics['CPC']}")
            col_p3.metric("ROI", f"{metrics['ROI']:.2%}")
        else:
            st.write("No impressions simulated for this segment.")
        
        st.divider()
        
    st.success("Simulation complete! Check the metrics above.")