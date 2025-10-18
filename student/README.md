\# 🎓 Predicting Student Performance using Data Mining



\## 📘 Overview

This project predicts students’ final grades (`G3`) based on demographic and school-related features using \*\*Weka\*\* and \*\*Python (Pandas)\*\*.



Dataset: \[UCI Student Performance Dataset](https://archive.ics.uci.edu/ml/datasets/Student+Performance)



---



\## ⚙️ Tools \& Techniques

\- \*\*Tools:\*\* Weka, Python, Pandas

\- \*\*Techniques:\*\* Linear Regression, SImpleKMeans, Feature Selection (CfsSubsetEval + BestFirst)

\- \*\*Evaluation:\*\* 10-fold Cross-Validation, Correlation Coefficient, MAE



---



\## 🧩 Steps

1\. Preprocessed dataset (`.csv` → `.arff`) using Python.

2\. Loaded and analyzed data in Weka Explorer.

3\. Applied \*\*Linear Regression\*\* and \*\*M5P\*\* to predict `G3`.

4\. Identified key predictors like previous grades (`G1`, `G2`), study time, and absences.



---



\## 📊 Results

\- \*\*Correlation Coefficient:\*\* ~0.84

\- \*\*Mean Absolute Error:\*\* ~1.5

\- \*\*Top Predictors:\*\* `G1`, `G2`, `studytime`, `absences`



---



\## 📈 Visualization

!\[Predicted vs Actual](images/predicted\_vs\_actual\_G3.png)



---

\## 🧠 Models Implemented



\### 1️⃣ Linear Regression

\- \*\*Goal:\*\* Predict final student grade (`G3`) using academic and behavioral attributes.

\- \*\*Algorithm:\*\* Linear Regression (Weka)

\- \*\*Result Highlights:\*\*

  - Correlation coefficient: 0.84

  - Mean absolute error: 1.53

\- \*\*Model file:\*\* `models/LinearRegression.model`

\- \*\*Visualization:\*\*

  !\[Linear Regression Results](images/linear-regression-result.png)



\### 2️⃣ SimpleKMeans Clustering

\- \*\*Goal:\*\* Group students with similar performance and behavior.

\- \*\*Algorithm:\*\* SimpleKMeans (5 clusters)

\- \*\*Cluster Attributes:\*\* G3

\- \*\*Visualization:\*\*

  !\[kmeans Clusters](images/SimpleKMeans\_result.png)

\- \*\*Model file:\*\* `models/Simplekmeans.model`





\## 🧠 Insights

\- Academic history and study habits strongly influence performance.

\- The model performs well with moderate error.



---



