import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from textblob import TextBlob

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Customer Experience Dashboard",
    page_icon="📊",
    layout="wide"
)

# ---------- TITLE ----------
st.title("📊 Customer Experience Dashboard")
st.markdown(
    """
    Gain insights into customer satisfaction, delivery performance, and overall experience.  
    Identify **at-risk customers** and take proactive action to improve retention.
    """,
)

st.divider()

# ---------- LOAD DATA ----------
feedback = pd.read_csv("customer_feedback.csv")
delivery = pd.read_csv("delivery_performance.csv")
orders = pd.read_csv("orders.csv")

merged = feedback.merge(delivery, on="Order_ID", how="left")
merged = merged.merge(orders, on="Order_ID", how="left")

merged["Delivery_Delay_Days"] = merged["Actual_Delivery_Days"] - merged["Promised_Delivery_Days"]
merged["Would_Recommend"] = merged["Would_Recommend"].map({"Yes": 1, "No": 0})
merged["Is_Delayed"] = merged["Delivery_Status"].apply(lambda x: 1 if "Delayed" in str(x) else 0)
merged["Sentiment"] = merged["Feedback_Text"].apply(lambda x: TextBlob(str(x)).sentiment.polarity)
merged["Sentiment_Label"] = merged["Sentiment"].apply(lambda x: "Positive" if x > 0.1 else ("Negative" if x < -0.1 else "Neutral"))

# ---------- METRICS ----------
col1, col2, col3, col4 = st.columns(4)
col1.metric("⭐ Average Rating", f"{merged['Rating'].mean():.2f}")
col2.metric("🚚 Avg Delivery Delay (Days)", f"{merged['Delivery_Delay_Days'].mean():.2f}")
col3.metric("💬 Recommendation Rate", f"{merged['Would_Recommend'].mean() * 100:.1f}%")
col4.metric("😟 Negative Sentiment %", f"{(merged['Sentiment_Label'].value_counts(normalize=True).get('Negative', 0) * 100):.1f}%")

st.divider()

# ---------- VISUALS ----------
colA, colB = st.columns(2)

with colA:
    st.subheader("⭐ Average Rating by Delivery Status")
    avg_rating = merged.groupby("Delivery_Status")["Rating"].mean().sort_values()
    fig, ax = plt.subplots(figsize=(5, 3))
    avg_rating.plot(kind="bar", color="#4b8bbe", ax=ax)
    ax.set_ylabel("Average Rating")
    ax.set_xlabel("")
    ax.set_title("Average Rating by Delivery Status")
    st.pyplot(fig)

with colB:
    st.subheader("💬 Recommendation Rate vs Delivery Timeliness")
    rec_rate = merged.groupby("Is_Delayed")["Would_Recommend"].mean()
    fig, ax = plt.subplots(figsize=(5, 3))
    rec_rate.plot(kind="bar", color=["#57cc99", "#ef233c"], ax=ax)
    ax.set_xticklabels(["On Time", "Delayed"], rotation=0)
    ax.set_ylabel("Recommendation Rate")
    ax.set_xlabel("")
    st.pyplot(fig)

st.divider()

# ---------- AT-RISK CUSTOMERS ----------
st.subheader("⚠️ At-Risk Customers")
st.markdown(
    "Customers with **low ratings** or **negative sentiment** are flagged for proactive outreach."
)

at_risk = merged[(merged["Rating"] <= 3) | (merged["Sentiment_Label"] == "Negative")]

st.dataframe(
    at_risk[["Order_ID", "Customer_Segment", "Rating", "Sentiment_Label", "Delivery_Status", "Feedback_Text"]],
    hide_index=True,
    use_container_width=True
)

st.success(f"✅ Total At-Risk Customers: {len(at_risk)}")

# ---------- FOOTER ----------
st.markdown("---")
st.caption("© 2025 OFI Services | Built with ❤️ using Streamlit")
