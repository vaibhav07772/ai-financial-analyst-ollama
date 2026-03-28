import streamlit as st
from crew import run_crew
from rag import retrieve_data

st.set_page_config(page_title="AI Financial Analyst", layout="centered")

st.title("💰 AI Financial Analyst (Offline - Ollama)")

#Inputs
startup = st.text_input("Startup Name")
revenue = st.text_input("Revenue (₹/month)")
cac = st.text_input("CAC")
ltv = st.text_input("LTV")

if st.button("Analyze Startup"):

    #Validate inputs
    if not startup or not revenue or not cac or not ltv:
        st.warning("Please fill all fields")
        st.stop()

    # Metric Calculation
    try:
        ratio = float(ltv) / float(cac)
        ratio = round(ratio, 2)
        st.metric("LTV/CAC Ratio", ratio)
    except:
        st.error("Invalid CAC or LTV values")
        st.stop()

    #Input for AI (VERY IMPORTANT)
    user_input = f"""
    Startup: {startup}
    Revenue: {revenue}
    CAC: {cac}
    LTV: {ltv}
    LTV/CAC Ratio: {ratio}
    """

    # RAG Data
    with st.spinner("Fetching market data..."):
        try:
            rag_data = retrieve_data(user_input)
        except Exception as e:
            st.warning("RAG data not loaded, continuing without it...")
            rag_data = ""

    #  AI Analysis
    with st.spinner("Analyzing startup..."):
        result = run_crew(user_input, rag_data)

    #  Output
    st.subheader("📊 AI Analysis Result")
    st.markdown(result)