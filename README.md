Customer Sales & Retention Analysis

A Python-based data analysis pipeline that processes sales transactions and customer churn data to identify revenue trends and business health metrics.

Project Overview
This project performs an end-to-end analysis of two datasets: sales_data.csv and customer_churn.csv. It cleans raw data, merges disparate datasets using standardized IDs, and generates visual insights to drive business decisions.

Key Features
Data Cleaning: Automated removal of duplicates and handling of missing values.

CLV Calculation: Measures "Customer Lifetime Value" by combining current sales with historical charges.

Retention Analysis: Calculates a 89.40% retention rate using binary encoded churn data.

Market Basket Analysis: Identifies cross-selling opportunities (e.g., Laptop buyers who need Monitors).

Visualizations: Includes Daily Sales Trends (Line), Product/Regional Revenue (Bar), and Retention splits (Pie).

Tech Stack
Python 3.x

Pandas: Data manipulation and pivot tables.

Matplotlib: Data visualization and charting.

File Structure
Employee_data_project/: Folder containing raw CSV data.

main.py: The primary Python script containing the analysis logic.

requirements.txt: List of necessary Python libraries.

How to Run
Clone this repository.

Install dependencies:

Bash
pip install -r requirements.txt
Run the analysis:

Bash
python main.py

Sample Insights
Daily Trends: Sales peaks are identified using chronological sorting.

Regional Focus: High-performing regions are isolated via pivot tables for targeted marketing.

Retention: 10.6% churn rate identified as a primary area for loyalty program intervention.