# DataLens 📊

A data analysis and quality assessment tool built with Python and Streamlit.

## Overview

DataLens is a web-based application that helps users explore datasets and identify basic data quality issues.

Users can upload CSV and Excel files, preview their data, inspect column information, analyze missing values, and generate downloadable HTML reports.

The goal of DataLens is to make initial data inspection faster and easier without manually examining entire datasets.

## Features

- **CSV and Excel Upload:** Upload CSV and XLSX files.
- **Data Preview:** Preview uploaded datasets before processing.
- **Header Configuration:** Choose how column headers are identified.
- **Empty Row Removal:** Automatically remove completely empty rows.
- **Column Information:** Identify and display column data types.
- **Missing Values Analysis:** Detect missing values, calculate their counts and percentages, and identify their row locations.
- **HTML Report Generation:** Generate and download structured HTML analysis reports.
- **Logging:** Record application events and errors.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application framework |
| Pandas | Data processing and analysis |
| Jinja2 | HTML report generation |
| HTML | Report structure |
| CSS | User interface and report styling |
| Logging | Application event and error tracking |
| OpenPyXL | Excel file reading |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/fahimehhhh/DataLens.git
```

### 2. Navigate to the project directory

```bash
cd DataLens
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the application

```bash
streamlit run app.py
```

The application will open in your default web browser.

## Project Structure

```text
DataLens/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── streamlit.css
├── style.css
│
└── templates/
    └── report.html
```

## File Description

| File | Description |
|---|---|
| `app.py` | Main application logic and data processing |
| `streamlit.css` | Styles for the Streamlit interface |
| `style.css` | Styles for the generated HTML report |
| `templates/report.html` | Jinja2 HTML report template |
| `requirements.txt` | Project dependencies |
| `.gitignore` | Specifies files and directories ignored by Git |

## Project Status

DataLens is currently under development. New features and improvements may be added in future versions.