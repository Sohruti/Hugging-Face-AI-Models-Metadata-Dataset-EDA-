# Hugging Face AI Models Metadata Explorer

A complete data analytics project that collects, cleans, and analyzes metadata of AI models available on the Hugging Face Hub using Python, Pandas, and Jupyter Notebook.

---

## Overview

This project demonstrates an end-to-end data analytics workflow, beginning with data collection from the Hugging Face REST API and ending with exploratory data analysis and visualization.

The project covers:

- Data Collection
- Data Cleaning and Preprocessing
- Feature Engineering
- Exploratory Data Analysis (EDA)
- Data Visualization
- Insight Generation

---

## Project Structure

```
AI-Models-Explorer/
│
├── data/
│   ├── raw_models.json
│   └── ai_models.csv
│
├── notebooks/
│   └── analysis.ipynb
│
├── src/
│   ├── fetch_data.py
│   └── clean_data.py
│
└── README.md
```

---

## Step 1: Data Collection

The project retrieves publicly available AI model metadata from the Hugging Face REST API.

**API Endpoint**

```
https://huggingface.co/api/models
```

The retrieved JSON response is stored in:

```
data/raw_models.json
```

---

## Step 2: Data Cleaning

The raw JSON data is converted into a structured CSV dataset suitable for analysis.

The cleaning process includes:

- Removing unnecessary fields
- Handling missing values
- Standardizing column names
- Parsing publication dates
- Extracting organization names
- Extracting license information
- Calculating tag counts
- Creating additional features such as publication year and month

The cleaned dataset is exported as:

```
data/ai_models.csv
```

---

## Dataset Features

| Column | Description |
|--------|-------------|
| model_name | Name of the AI model |
| organization | Model owner or organization |
| downloads | Total downloads |
| likes | Community likes |
| pipeline | AI task |
| library | Framework or library |
| created_at | Creation timestamp |
| created_year | Publication year |
| created_month | Publication month |
| tag_count | Number of associated tags |
| license | Model license |
| region | Extracted region (if available) |
| trending_score | Trending score from the API |

---

## Step 3: Exploratory Data Analysis

The notebook explores the dataset using descriptive statistics and visualizations to understand model popularity, publication trends, AI task distribution, and relationships between different features.

### Questions Answered

### Dataset Overview

- How many AI models are included in the dataset?
- How many features does the dataset contain?
- What are the data types of each column?
- Are there missing values?

### Popularity Analysis

- Which models have the highest downloads?
- Which models have the highest likes?
- Which organizations publish the most popular models?

### Pipeline Analysis

- Which AI tasks are most common?
- Which pipelines have the highest average downloads?
- Which pipelines receive the highest average likes?

### Library Analysis

- Which libraries are most frequently used?
- Which libraries are associated with the most popular models?

### Organization Analysis

- Which organizations publish the largest number of models?
- Which organizations have the highest average downloads?
- Which organizations receive the most community engagement?

### Time Analysis

- How many models are published each year?
- How many models were published during 2026?
- What are the monthly publication trends?

### Relationship Analysis

- Is there a relationship between downloads and likes?
- Does the number of tags influence model popularity?
- Which variables show strong correlations?

---

## Visualizations

The notebook includes:

- Distribution plots
- Bar charts
- Horizontal bar charts
- Line charts
- Scatter plots
- Histograms
- Correlation heatmap

---

## Technologies Used

- Python
- Requests
- Pandas
- Matplotlib
- Jupyter Notebook

---

## Data Source

Hugging Face Model Hub

API Endpoint:

```
https://huggingface.co/api/models
```

---

## Applications

This dataset can be used for:

- Exploratory Data Analysis
- Machine Learning
- AI Ecosystem Research
- Trend Analysis
- Data Visualization
- Educational Projects

---

## Author

Shruti Ingole

This project was developed as part of a Python and Data Analytics portfolio, demonstrating practical skills in API integration, data preprocessing, feature engineering, exploratory data analysis, and visualization.