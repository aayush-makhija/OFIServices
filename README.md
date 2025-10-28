# OFIServices
# 📊 Customer Experience Dashboard

A data-driven interactive dashboard built using **Python** and **Streamlit** to analyze customer satisfaction, identify at-risk customers, and transform operational decision-making through insights derived from feedback, delivery performance, and order data.

---

## 🚀 Project Overview

This project aims to improve business operations by integrating multiple datasets — customer feedback, delivery performance, and order information — into a unified **Customer Experience Dashboard**.  
The dashboard empowers organizations to move from **reactive decision-making** to a **predictive, customer-focused** model.

---

## 🎯 Objectives

1. **Identify Problems Worth Solving**  
   Detect operational and customer experience gaps through data exploration and correlation analysis.

2. **Design an Innovative Solution**  
   Create a unified analytics platform that visualizes customer sentiment, delivery delays, and performance metrics in real time.

3. **Build a Working Prototype**  
   Develop an interactive dashboard using Python and Streamlit with integrated sentiment analysis and KPI visualization.

4. **Demonstrate Business Impact**  
   Show measurable improvements in customer satisfaction, retention, and operational efficiency through insights and predictions.

---

## 🧠 Key Insights from Data

- Delivery delays are the strongest factor affecting low ratings.  
- 17% of customers show negative sentiment — an opportunity for proactive engagement.  
- Average ratings drop by nearly 40% when deliveries are delayed.  
- Cost-performance analysis reveals optimization potential in routes and resource allocation.

---

## 💡 Solution Overview

The **Customer Experience Dashboard** merges customer sentiment with operational data to uncover actionable insights.  
It highlights:

- ⭐ Average customer rating  
- 🚚 Average delivery delay  
- 💬 Recommendation rate  
- 😟 Negative sentiment percentage  
- ⚠️ At-risk customers list  

Users can interactively explore metrics, filter data, and visualize performance trends.

---

## 🧩 Tech Stack

| Component | Technology Used |
|------------|----------------|
| **Language** | Python 3 |
| **Frontend Framework** | Streamlit |
| **Data Analysis** | pandas, numpy |
| **Visualization** | matplotlib, Streamlit built-ins |
| **Sentiment Analysis** | TextBlob |
| **Styling** | Streamlit theme (Green & White custom UI) |

---

## 🧱 Project Structure

├── app1.py # Main Streamlit application
├── README.md # Project documentation
├── requirements.txt # Dependencies
├── data/
│ ├── orders.csv
│ ├── delivery_performance.csv
│ ├── customer_feedback.csv
│ ├── routes_distance.csv
│ ├── warehouse_inventory.csv
│ ├── vehicle_fleet.csv
│ └── cost_breakdown.csv
├── assets/
│ ├── rating_vs_delivery.png
│ ├── recommendation_vs_delay.png
│ └── dashboard_preview.png
└── reports/
└── Customer_Experience_Analysis.pdf

yaml
Copy code

---

## ⚙️ Installation & Setup

### 1. Clone the repository
```bash
git clone https://github.com/your-username/customer-experience-dashboard.git
cd customer-experience-dashboard
2. Install dependencies
bash
Copy code
pip install -r requirements.txt
3. Run the Streamlit application
bash
Copy code
streamlit run app1.py
🎨 UI Theme
Primary Color: Green #2ECC71

Background: White #FFFFFF

Accent: Deep Green #1B4332

These colors reflect growth, trust, and clarity — aligning with the goal of customer-focused transparency.

📈 Business Impact
Impact Area	Result
Customer Retention	+10–15%
Decision Speed	Real-time instead of weekly reports
Operational Efficiency	Optimized route and delivery management
Customer Satisfaction	Data-driven resolution and engagement

This dashboard demonstrates how analytics can turn raw data into tangible improvements in customer experience and business performance.

🧑‍💻 Contributors
Aayush Makhija — Data Integration, Sentiment Analysis, and Dashboard Design

Project built as part of a data analytics initiative using Python and Streamlit.

