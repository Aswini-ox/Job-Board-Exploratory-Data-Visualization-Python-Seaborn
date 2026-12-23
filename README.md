# 📊 Exploratory Data Analysis 

An interactive Streamlit dashboard for exploring any tabular dataset —
upload a CSV/Excel file (or use the bundled sample) and instantly get
overview stats, descriptive statistics, visualizations, correlation
analysis, outlier detection, auto-generated insights, and exportable
reports.

## ✨ Features

- **Data Loading** — Upload CSV/Excel files or use the bundled sample dataset
- **Overview** — Shape, dtypes, missing values, duplicates, memory usage, head/tail preview
- **Statistics** — Descriptive stats for numeric & categorical columns, value counts
- **Visualization** — Histograms, box plots, scatter plots, bar charts, line charts, pie charts (Plotly)
- **Correlation** — Pearson/Spearman/Kendall correlation heatmaps + top correlated pairs
- **Outlier Detection** — IQR and Z-score methods with visual inspection
- **Insights** — Auto-generated plain-language summary of key dataset patterns
- **Export** — Download the dataset (CSV/Excel) or a full Markdown EDA report

## 🗂️ Project Structure

```
Exploratory-Data-Analysis-Dashboard/
│
├── requirements.txt
├── README.md
├── .gitignore
├── LICENSE
│
├── data/
│   └── sample_dataset.csv
│
├── utils/
│   ├── __init__.py
│   ├── loader.py
│   ├── overview.py
│   ├── statistics.py
│   ├── visualization.py
│   ├── correlation.py
│   ├── outliers.py
│   ├── insights.py
│   └── export.py
│
├── screenshots/
└── app.py
```

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/Exploratory-Data-Analysis-Dashboard.git
cd Exploratory-Data-Analysis-Dashboard
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the app
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## 🧭 How to Use

1. Open the sidebar and either upload your own CSV/Excel file or select
   **"Use sample dataset"**.
2. Use the **Navigate** section in the sidebar to move between Overview,
   Statistics, Visualization, Correlation, Outliers, Insights, and Export.
3. Download your cleaned/exported data or a full Markdown report from the
   **Export** tab.

## 🛠️ Tech Stack

- **Streamlit** — web app framework
- **Pandas / NumPy** — data manipulation
- **Plotly** — interactive visualizations
  
  ## 👨‍💻 Author

**Murli Manohar Tiwari**

- B.Tech Computer Science (AI & ML)
- Python Developer | Data Analytics Enthusiast | AI & ML Enthusiast
- LinkedIn: https://www.linkedin.com/in/mm-tiwari

## 📄 License

This project is licensed under the MIT License — see [LICENSE](LICENSE) for details.
