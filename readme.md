# 🦠 COVID-19 Data Analysis Dashboard

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Library-Pandas-orange.svg)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Library-Matplotlib-green.svg)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Library-Seaborn-red.svg)](https://seaborn.pydata.org/)

A professional-grade CLI tool designed to process, transform, and visualize global COVID-19 datasets. This project demonstrates end-to-end data engineering—from raw CSV ingestion to interactive statistical plotting.

---

## 📊 Dashboard Preview

![COVID-19 Analysis Dashboard](dashboard.png)
*Figure 1: Sample visualization showing case trends and statistical growth rates.*

---

## 🚀 Key Features

* **💾 Dynamic Data Loading**: Handles large-scale CSV datasets with robust error handling.
* **🛠️ ETL Pipeline**: Automated data transformation including grouping, transposition, and time-series indexing.
* **📈 Advanced Analytics**: 
    * Daily case delta calculations.
    * Percentage-based growth rate tracking.
* **🎨 Dual-Engine Visualization**:
    * **Matplotlib**: High-performance, customizable time-series plots.
    * **Seaborn**: Aesthetic, statistical heatmaps and line graphs.
* **📁 Export Functionality**: Save high-resolution (12x6) analysis plots as PNG files for reports.

---

## 🛠️ Technical Stack

* **Language:** Python
* **Data Manipulation:** `Pandas`, `NumPy`
* **Visualization:** `Matplotlib`, `Seaborn`

---

## ⚙️ How to Run

1.  **Clone the Repository:**
    ```bash
    git clone [https://github.com/your-username/covid-analysis-dashboard.git](https://github.com/your-username/covid-analysis-dashboard.git)
    cd covid-analysis-dashboard
    ```

2.  **Install Dependencies:**
    ```bash
    pip install pandas numpy matplotlib seaborn
    ```

3.  **Execute the Program:**
    ```bash
    python final_project.py
    ```

---

## 📋 Program Workflow

1.  **Load**: Import your confirmed cases CSV file.
2.  **Transform**: Automatically clean and re-index data for time-series analysis.
3.  **Analyze**: Input a specific country to calculate daily shifts and growth trends.
4.  **Visualize**: Generate interactive charts or save them directly to your local directory.

---

## 👨‍💻 Author

**Meet Mehta** *Computer Science Student & Developer*

---
*Disclaimer: This tool is for educational purposes and data visualization practice.*