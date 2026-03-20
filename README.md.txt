 Superstore Sales Dashboard (Interactive Data Analysis)
 Project Overview

This project is an end-to-end data analysis and interactive dashboard application built using the Superstore dataset.

It combines data preprocessing, exploratory analysis, and real-time visualization through a Streamlit web app to support data-driven decision making.

The application allows users to dynamically filter data and explore key business metrics such as sales, profit, and customer activity.

 Key Features

  Date Range Filtering – Analyze performance across time

  Region Filtering – Compare regional sales performance

 Interactive KPIs

  Total Sales

  Total Profit

  Number of Orders

  Number of Customers

  Dynamic Visualizations

  Sales by Category

  Top Sub-Categories

  Monthly Sales Trend

  Download Option – Export filtered dataset as CSV

 Technologies Used

  Python

  Pandas – Data preprocessing & analysis

  Streamlit – Interactive dashboard

  Plotly Express – Data visualization

  Modular Python Structure (src/)

 Project Structure
superstore-sales-dashboard/
│
├── app.py                  # Streamlit dashboard
│
├── data/
│   └── Sample - Superstore.csv
│
├── src/
│   ├── preprocess.py       # Data loading & cleaning
│   ├── explore.py          # (EDA / optional analysis)
│   └── test_preprocess.py  # Basic testing
│
└── README.md
 Data Preprocessing

 Cleaned column names (removed hidden characters)

 Converted date columns (Order Date, Ship Date)

 Converted numeric fields (Sales, Profit, Discount, etc.)

 Removed invalid/missing records

 Ensured data consistency for analysis

 Dashboard Insights

The dashboard enables users to:

Identify top-performing product categories

Analyze monthly sales trends

Detect high-revenue sub-categories

Compare performance across regions

Monitor profitability in real-time


 How to Run the Project
1. Clone the repository
git clone https://github.com/your-username/superstore-sales-dashboard.git
cd superstore-sales-dashboard
2. Install dependencies
pip install pandas streamlit plotly
3. Run the app
streamlit run app.py
 Example Use Cases

Business performance tracking

Sales trend analysis

Data-driven decision support

Portfolio project for data analyst roles

 Future Improvements

  Add profit vs discount analysis

  Customer segmentation (RFM)

  Deploy online (Streamlit Cloud)

  Add more advanced filters (Segment, Ship Mode)

  Machine learning for sales prediction

 Why This Project Matters

This project demonstrates:

Data cleaning & preprocessing skills

Analytical thinking

Dashboard design

Ability to turn raw data into insights

End-to-end project ownership