<p align="center">
  <img src="Football%20Performance%20Intelligence%20Lab.png"
       alt="Football Performance Intelligence Lab"
       width="100%">
</p>
# ⚽ Football Performance Intelligence Lab

**An End-to-End Football Analytics and Performance Intelligence Platform**

[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)](https://streamlit.io/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)](https://pandas.pydata.org/)
[![NumPy](https://img.shields.io/badge/NumPy-Numerical%20Computing-013243?logo=numpy)](https://numpy.org/)

## 🌐 Live Application

**Explore the deployed dashboard:**  
[Football Performance Intelligence Lab – Live Demo](https://football-performance-intelligence-lab-jwgywd7rxtcpqp3g7pqyjd.streamlit.app/)

## 📌 Project Overview

Football Performance Intelligence Lab is an end-to-end football analytics project developed using StatsBomb Open Data, Python, Pandas, NumPy and Matplotlib.

The platform analyzes football match events, team performance, player statistics and tactical patterns. It transforms structured match data into meaningful insights through data analysis and interactive visualizations.

The initial research case study focuses on the Barcelona vs Real Madrid La Liga match from the 2019/2020 season.

## 🎯 Project Objectives

- Analyze football match events and performance.
- Evaluate team passing and shooting statistics.
- Compare team-level performance.
- Explore player performance and ratings.
- Understand tactical patterns and passing networks.
- Present football analytics through interactive dashboards.

## 📊 Dataset Information

| Attribute | Details |
|---|---|
| Data Source | StatsBomb Open Data |
| Competition | La Liga |
| Season | 2019/2020 |
| Match | Barcelona vs Real Madrid |
| Match ID | 303596 |
| Match Date | 18 December 2019 |

**Dataset source:** [StatsBomb Open Data – GitHub](https://github.com/statsbomb/open-data)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computation |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboard |
| SQLite | Database management |
| Git | Version control |
| GitHub | Source code management |
| Streamlit Community Cloud | Application deployment |

## 🔍 Analysis Performed

1. Competition exploration
2. Match exploration
3. Event analysis
4. Team passing analysis
5. Passing accuracy calculation
6. Team shot analysis
7. Shot outcome analysis
8. Match performance visualization
9. Player performance analysis
10. Tactical and positional analysis

## 📈 Key Findings

| Metric | Barcelona | Real Madrid |
|---|---:|---:|
| Completed Passes | 533 | 486 |
| Passing Accuracy | 87.52% | 84.38% |
| Total Shots | 9 | 17 |
| Goals | 0 | 0 |

**Match Result:** Barcelona 0 – 0 Real Madrid

### Key Observations

- Barcelona recorded more completed passes.
- Barcelona achieved higher passing accuracy.
- Real Madrid recorded more shots.
- Neither team scored during the match.

## 🚀 Interactive Dashboard Modules

The Streamlit application provides five analytical modules:

### 1. Match Overview
Displays match information, final score and key performance indicators.

### 2. Team Performance
Explores team statistics, passing performance and comparative analysis.

### 3. Match Insights
Presents match-level statistical insights and visualizations.

### 4. Tactical Analysis
Explores passing networks, player positioning, formations and ball progression.

### 5. Player Intelligence
Provides player performance rankings, ratings, comparisons and expected-goal analysis.

## 📊 Visualizations

### 1. Match Performance

![Match Performance](https://github.com/Kathir76/Football-Performance-Intelligence-Lab/raw/master/data/exports/match_performance.png)

### 2. Passing Accuracy

![Passing Accuracy](https://github.com/Kathir76/Football-Performance-Intelligence-Lab/raw/master/data/exports/passing_accuracy.png)

### 3. Shot Outcomes

![Shot Outcomes](https://github.com/Kathir76/Football-Performance-Intelligence-Lab/raw/master/data/exports/shot_outcomes.png)

## 🏗️ System Architecture

```text
        StatsBomb Open Data
                 |
                 v
         Data Collection
                 |
                 v
        Data Preprocessing
                 |
                 v
         Data Analysis
                 |
          +------+------+
          |             |
          v             v
      SQLite DB     Processed CSV
          |             |
          +------+------+
                 |
                 v
          Streamlit App
                 |
       +---------+---------+
       |         |         |
       v         v         v
     Match     Team      Player
    Overview Performance Intelligence
       |
       v
    Tactical Analysis
       |
       v
     Match Insights
       |
       v
  Streamlit Community Cloud
```

## 📁 Project Structure

```text
Football-Performance-Intelligence-Lab/
│
├── app.py
├── requirements.txt
├── requirements_reproducibility.txt
├── README.md
│
├── data/
│   ├── processed/
│   └── exports/
│
├── database/
│   └── football_analytics.db
│
├── app/
├── docs/
├── models/
├── notebooks/
├── reports/
├── sql/
├── src/
└── tests/
```
## Visualizations

### 1. Match Performance
![Match Performance](data/exports/match_performance.png)

### 2. Passing Accuracy
![Passing Accuracy](data/exports/passing_accuracy.png)

### 3. Shot Outcomes
![Shot Outcomes](data/exports/shot_outcomes.png)



## ⚙️ Installation and Execution

### 1. Clone the repository

```bash
git clone https://github.com/Kathir76/Football-Performance-Intelligence-Lab.git
```

### 2. Navigate to the project directory

```bash
cd Football-Performance-Intelligence-Lab
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the dashboard

```bash
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

## ☁️ Deployment

The application is deployed using Streamlit Community Cloud.

- Repository: [GitHub Repository](https://github.com/Kathir76/Football-Performance-Intelligence-Lab)
- Deployment: Streamlit Community Cloud
- Entry point: `app.py`

## 🔮 Future Enhancements

- Advanced player scouting and comparison.
- Multi-season performance analysis.
- Interactive match outcome prediction.
- Explainable AI for football predictions.
- Advanced tactical visualization.
- Downloadable match analysis reports.

## 👨‍💻 Developer

**Kathiravan S**

B.Tech – Artificial Intelligence and Data Science  
Karpaga Vinayaga College of Engineering and Technology

- GitHub: [Kathir76](https://github.com/Kathir76)
- LinkedIn: [Kathiravan S](https://www.linkedin.com/in/kathiravan-s-9a06082a7)

---

**Football Performance Intelligence Lab**

*Turning Football Data into Performance Insights.*

⭐ If you find this project interesting, consider starring the repository!

