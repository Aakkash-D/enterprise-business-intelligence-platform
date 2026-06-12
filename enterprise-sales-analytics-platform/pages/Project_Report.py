import streamlit as st

st.set_page_config(
    page_title="Project Report",
    page_icon="📑",
    layout="wide"
)

st.title("📑 Enterprise Sales Analytics & Customer Churn Prediction Platform")

st.markdown("---")

st.header("📌 Project Overview")

st.write("""
This project is an end-to-end data analytics and machine learning platform that
integrates data cleaning, SQL analytics, business dashboards, customer churn
prediction, and API deployment into a single application.

The objective is to transform raw business data into actionable insights while
also predicting customer churn using machine learning.
""")

st.markdown("---")

st.header("🧹 Task 1: Data Cleaning")

st.write("""
- Profiled the raw dataset.
- Removed duplicate records.
- Handled missing values.
- Standardized inconsistent categories.
- Converted incorrect data types.
- Generated a cleaned dataset for downstream analysis.
""")

st.success("Output: cleaned_sales.csv")

st.markdown("---")

st.header("🗄️ Task 2: SQL Analytics")

st.write("""
Performed advanced SQL analysis using SQLite.

Implemented analyses include:

- Revenue, Cost & Contribution Margin per Customer
- Top 3 Customers by Revenue in Each Region
- Month-over-Month Revenue Trend
- Lowest Margin Customers & Products Driving Loss

SQL concepts used:
- GROUP BY
- CTE (Common Table Expressions)
- Window Functions
- Aggregate Functions
""")

st.markdown("---")

st.header("📊 Task 3: Interactive Dashboard")

st.write("""
Built an interactive Streamlit dashboard featuring:

- Revenue KPI
- Margin KPI
- Margin Percentage
- Customer Count
- Region Filter
- Category Filter
- Revenue Trend Chart
- Top Customers Chart
- Margin by Category
- Business Insight Callout
""")

st.markdown("---")

st.header("🤖 Task 4: Customer Churn Prediction")

st.write("""
Developed a machine learning pipeline for customer churn prediction.

Workflow:

- Exploratory Data Analysis
- Data Preprocessing
- Feature Engineering
- Model Training
- Model Evaluation
- SHAP Explainability

Multiple models were compared and the best-performing model was selected.
""")

st.markdown("---")

st.header("🚀 Task 5: FastAPI Deployment")

st.write("""
The trained model was deployed using FastAPI.

Features include:

- REST API endpoint
- Input validation
- JSON responses
- Swagger documentation
- Startup model loading
- Cloud deployment on Render
""")

st.markdown("---")

st.header("🛠️ Technologies Used")

st.write("""
- Python
- Pandas
- SQLite
- SQL
- Streamlit
- Scikit-learn
- SHAP
- FastAPI
- Joblib
- Render
""")

st.markdown("---")

st.header("📈 Key Outcomes")

st.write("""
✔ Cleaned and standardized messy datasets.

✔ Performed advanced SQL analytics for business insights.

✔ Built an interactive business dashboard.

✔ Developed a customer churn prediction model.

✔ Deployed the model as a REST API.

✔ Integrated analytics and machine learning into one unified platform.
""")

st.markdown("---")

st.header("🎯 Conclusion")

st.info("""
This project demonstrates the complete data science lifecycle—from raw data
cleaning and SQL analytics to visualization, predictive modeling, and API
deployment—making it a comprehensive enterprise analytics solution.
""")