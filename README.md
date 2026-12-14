# 🛒 E-Commerce Sales Analysis Using Python

## 📌 Project Overview

This project focuses on analyzing e-commerce sales data to understand business performance, customer purchasing behavior, product performance, and revenue trends.

Using Python, NumPy, Pandas, and Matplotlib, I performed data cleaning, exploratory data analysis, and data visualization to extract meaningful business insights from sales data.

The main objective of this project is to transform raw sales data into useful information that can help businesses make better decisions.

## 🎯 Project Objectives

- Analyze overall sales performance.
- Identify top-selling products.
- Calculate total revenue.
- Analyze category-wise sales.
- Understand customer purchasing behavior.
- Compare sales performance across different cities.
- Analyze monthly revenue trends.
- Understand customer payment preferences.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| NumPy | Numerical calculations |
| Pandas | Data cleaning and analysis |
| Matplotlib | Data visualization |
| Jupyter Notebook | Data exploration |
| Git | Version control |
| GitHub | Project hosting |

## 📂 Project Structure

```text
Ecommerce-Sales-Analysis/
│
├── datasets/
│   ├── ecommerce_sales_150_orders.csv
│   └── cleaned_sales.csv
│
├── notebooks/
│   └── sales_analysis.ipynb
│
├── src/
│   ├── data_cleaning.py
│   ├── analysis.py
│   └── visualization.py
│
├── outputs/
│   ├── charts/
│   └── business_insights.md
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 📊 Dataset Information

The project uses an e-commerce sales dataset containing 150 orders.

### Dataset Columns

| Column | Description |
|---|---|
| Order_ID | Unique order identification |
| Order_Date | Date of purchase |
| Customer_ID | Customer identification |
| Product | Purchased product |
| Category | Product category |
| Quantity | Number of units purchased |
| Unit_Price | Price per unit |
| Payment_Method | Payment method used |
| City | Customer's city |

Additional calculated column:

- **Total_cost:** Quantity × Unit_Price.

## ⚙️ Project Workflow

### Phase 1: Project Setup
- Created the project directory.
- Organized folders and Python files.
- Created a virtual environment.
- Installed the required libraries.
- Initialized Git.

### Phase 2: Data Collection and Exploration
- Imported the required libraries.
- Loaded the CSV dataset using Pandas.
- Explored the dataset using `head()`, `tail()`, and `shape`.
- Checked data types.
- Identified missing values and duplicates.
- Generated statistical summaries.

### Phase 3: Data Cleaning
- Handled missing values.
- Used mode imputation for categorical columns.
- Handled missing product prices using product information.
- Standardized category names.
- Removed invalid quantity records.
- Converted date columns into datetime format.
- Identified and handled invalid dates.
- Exported the cleaned dataset.

### Phase 4: Data Analysis
Performed sales analysis using Pandas and NumPy.

- Total revenue calculation.
- Top-selling product identification.
- Category-wise revenue analysis.
- Monthly sales analysis.
- Top customer identification.
- Payment method analysis.
- City-wise sales comparison.

### Phase 5: Data Visualization

Created visualizations using Matplotlib:

1. City-wise Sales Comparison.
2. Payment Methods Distribution.
3. Top 10 Products.
4. Category-wise Revenue.
5. Monthly Sales Trend.

### Phase 6: Business Insights

Analyzed the visualizations to identify:

- Highest-revenue city.
- Most popular payment method.
- Best-selling products.
- Highest-performing month.
- Category performance.

### Phase 7: GitHub Deployment

- Maintained project versions using Git.
- Organized the project repository.
- Documented the project using README.
- Uploaded project files to GitHub.

## 📈 Key Business Insights

Based on the current visualizations:

- Hyderabad generates the highest revenue among the analyzed cities.
- Chennai is the second-highest revenue-generating city.
- UPI is the most popular payment method, accounting for approximately 39.21% of transactions.
- Business Strategy is the highest-selling product by quantity.
- June records the highest monthly sales.
- July records the lowest monthly sales.

## 🚀 Installation and Execution

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd Ecommerce-Sales-Analysis
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the project

Open the Jupyter Notebook:

```bash
jupyter notebook
```

Open `notebooks/sales_analysis.ipynb` to explore the analysis.

## 🎓 Learning Outcomes

Through this project, I gained practical experience in:

- Python programming.
- NumPy numerical operations.
- Pandas data manipulation.
- Data cleaning and preprocessing.
- Exploratory Data Analysis (EDA).
- Matplotlib data visualization.
- Git and GitHub version control.
- Understanding real-world data analysis workflows.

## 👨‍💻 Author

**Lebaka Rohith kumar reddy**

Python | NumPy | Pandas | Matplotlib | Git | GitHub

---

⭐ If you find this project interesting, feel free to explore the repository!