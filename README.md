# 🚆 Railway Analytics Hub

### Train Schedule Analysis & Route Enquiry System

![Python](https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?style=for-the-badge&logo=streamlit)
![Project](https://img.shields.io/badge/Project-Completed-brightgreen?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)

---

## 📌 Problem Statement

Railway passengers often face difficulties in identifying direct trains, understanding route patterns, and analyzing station traffic efficiently.
Traditional train enquiry systems mainly focus on timetable display and lack interactive analytics, route insights, and visual analysis capabilities.

The major challenges identified were:

* Difficulty in finding direct trains between stations
* Lack of interactive route analysis
* Poor visualization of train traffic data
* Large railway datasets being difficult to interpret manually
* No centralized analytics dashboard for route insights

---

# ✅ Proposed Solution

To solve these problems, an interactive Railway Analytics Hub was developed using Python and Streamlit.

The system performs:

* Train schedule analysis
* Route-based train enquiry
* Station traffic analysis
* Route classification
* Data visualization using interactive charts
* Heatmap-based station analysis
* Real-time dashboard interaction

The project converts raw railway schedule data into meaningful analytics and user-friendly visual dashboards.

---

# 🎯 Objectives

* Analyze railway schedule datasets
* Clean and preprocess train data
* Identify high traffic stations
* Categorize train routes
* Develop an interactive route enquiry system
* Create advanced visualizations for analytics

---

# 🛠️ Solution Implemented

## 🔹 Level 1: Basic Data Review

### Problem

Understanding large railway datasets manually is difficult.

### Solution Implemented

* Explored dataset structure using Pandas
* Identified total records and attributes
* Analyzed train routes and stations
* Calculated number of stops per train

---

## 🔹 Level 2: Data Processing

### Problem

Train schedule data contained inconsistent formats and unprocessed values.

### Solution Implemented

* Standardized arrival and departure times
* Calculated journey durations
* Classified routes into:

  * Short
  * Medium
  * Long
* Generated station-wise train frequency counts

---

## 🔹 Level 3: Data Quality Checks

### Problem

Raw datasets may contain duplicate or missing records affecting analytics accuracy.

### Solution Implemented

* Removed duplicate records
* Handled missing values
* Validated route and station order
* Saved cleaned dataset for analysis

---

## 🔹 Level 4: Basic Analysis & Visualization

### Problem

Raw numerical data is difficult for users to interpret.

### Solution Implemented

Created visual analytics using:

* Bar charts
* Station traffic analysis
* Route comparison graphs
* Journey trend visualizations

---

## 🔹 Level 5: Advanced Analysis & Visualization

### Problem

Advanced railway trends and route patterns were difficult to identify.

### Solution Implemented

* Created pivot tables
* Developed cross-tab analysis
* Generated heatmaps
* Compared station-wise route distributions

---

## 🔹 Level 6: Final Interactive Capstone System

### Problem

Existing train enquiry systems lack interactive analytics dashboards.

### Solution Implemented

Developed a modern interactive web application featuring:

* Source-to-destination train search
* Dynamic route filtering
* Interactive charts
* Heatmaps
* KPI cards
* Glassmorphism UI
* Dark railway-themed dashboard

Users can interact with the dashboard in real-time to analyze routes and train traffic efficiently.

---

# ✨ Features

* 🚆 Interactive Train Search
* 📊 High Traffic Station Analytics
* 🥧 Route Distribution Pie Charts
* 🔥 Heatmap Analysis
* 📈 KPI Dashboard Cards
* 🌌 Glassmorphism User Interface
* 📋 Interactive Dataset Preview
* 🌐 Streamlit Web Application

---

# 🧰 Technologies Used

* Python
* Streamlit
* Pandas
* Matplotlib
* Seaborn

---

# 📂 Dataset Information

The dataset includes:

* Train Numbers
* Station Names
* Arrival & Departure Timings
* Distance Information
* Route Details

---

# 🚀 How to Run the Project

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Run Streamlit Application

```bash
streamlit run app.py
```

---

# 🌐 Live Streamlit Website

Add your deployed Streamlit website link here.

http://localhost:8501/

Network URL: http://192.168.0.5:8501

---

# 📸 Dashboard Modules

* Train Route Search
* Traffic Analytics
* Heatmaps
* Pie Charts
* KPI Cards
* Interactive Dashboard

---


# 📌 Conclusion

The Railway Analytics Hub successfully transforms railway schedule data into an interactive analytics dashboard.
The project demonstrates practical implementation of:

* Data preprocessing
* Data visualization
* Exploratory data analysis
* Interactive web application development
* Railway route analytics

The final system improves train route analysis and enhances user interaction through a modern analytics dashboard.
