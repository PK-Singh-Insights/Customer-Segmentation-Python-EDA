# 🐍 Customer Segmentation & Data Cleaning (Python)

A modular Python analytics pipeline that cleans raw customer transaction data, engineers average order value, assigns interpretable customer segments, and exports a summary chart.

---

## ⚠️ Note
This repository includes a reproducible Python script and sample input generation for portfolio demonstration purposes.

---

## 📌 Overview
Customer tables frequently contain inconsistent column names, duplicates, missing values, or skewed spend distributions before analysis can begin.

This project builds a repeatable Python workflow to:
- Standardize and **clean customer records**
- Engineer **Average Order Value (AOV)** safely
- Group customers into **actionable segments**
- Export a **visual segment summary**

---

## 🚀 Key Highlights
- Automated **schema normalization** (lowercase snake_case) and duplicate removal
- Safe numeric coercion (`errors="coerce"`) and division-by-zero protection
- Quartile and median-based **customer segmentation** using `np.select`
- Generated a clean bar chart output (`segment_summary.png`)

---

## 🏗️ Pipeline Components
- **`load_and_clean_data()`:** Column cleanup, deduplication, null checks, numeric casting
- **`segment_customers()`:** `High-Value Loyal`, `Frequent Core`, `High-Spend Occasional`, `Low-Engagement`
- **`summarize_and_plot()`:** Grouped KPI table and Matplotlib bar chart export

---

## 📊 Analysis Covered
- **Data Hygiene:** Unique customer counts and missing-field filtering
- **Spend & Frequency:** Average spend, average order count, and AOV per segment
- **Visual Reporting:** Segment distribution chart for quick review

---

## 🛠️ Tools & Technologies
- Python
- pandas & NumPy
- Matplotlib
- Exploratory Data Analysis (EDA)

---

## 🎯 Business Problem
Marketing and retention teams need a clear way to separate high-value repeat buyers from low-engagement accounts without hardcoding fragile rules.

---

## 💡 Business Recommendations
- Protect **High-Value Loyal** accounts with loyalty perks and early access
- Nudge **High-Spend Occasional** buyers toward repeat orders with targeted follow-ups
- Audit **Low-Engagement** records for data quality or reactivation campaigns

---

## 📬 Contact
**Praveen Kumar Singh**  
📍 Bengaluru, India  
💻 GitHub: https://github.com/PK-Singh-Insights
