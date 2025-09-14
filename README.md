# 📊 Assessment Report Generator

A professional tool for generating comprehensive HTML reports from CSV database assessments. Analyze data completeness, reliability, and create detailed statistical summaries with beautiful, professional styling.

## ✨ Features

- **Multi-Database Analysis**: Upload and analyze multiple CSV files simultaneously
- **Professional HTML Reports**: Generate publication-ready reports with modern styling
- **Macroparameters Summary**: Overview of key metrics across all databases
- **Detailed Analytics**: Column-by-column analysis with reliability metrics
- **Dashboard Integration**: Include links to related dashboards and visualizations
- **Modular Architecture**: Clean, maintainable code following Python best practices

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. Clone or download this repository
2. Install required dependencies:

```bash
pip install -r requirements.txt
```

### Running the Application

```bash
streamlit run app.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📋 Usage Guide

### 1. Report Configuration

- Enter a descriptive title for your report
- Set the report date (defaults to today)
- Specify who prepared the report

### 2. Dashboard Links (Optional)

- Add links to related dashboards or visualizations
- Use the ➕ button to add multiple links
- Use the 🗑️ button to remove unwanted links

### 3. Database Configuration

- Add databases with descriptive titles
- Include URLs for database access (optional)
- Upload CSV files for each database
- Use ➕/🗑️ buttons to manage databases

### 4. Generate Report

- Once all required fields are filled, the analysis will be displayed
- Download the professional HTML report using the download button

## 🏗️ Project Structure

```
assessment-report-generator/
├── app.py                      # Main Streamlit application
├── requirements.txt            # Python dependencies
├── README.md                  # Project documentation
└── src/
    ├── __init__.py            # Package initialization
    ├── analytics.py           # Data analysis functions
    ├── report_generator.py    # HTML report generation
    └── ui_components.py       # Reusable UI components
```

## 📊 Features Breakdown

### Data Analysis (`src/analytics.py`)

- **analyze_dataframe()**: Analyzes CSV data for completeness and reliability
- **generate_macroparameters_table()**: Creates summary statistics across databases
- **calculate_summary_statistics()**: Computes overall metrics

### Report Generation (`src/report_generator.py`)

- **generate_html_report()**: Creates professional HTML reports
- **create_filename_from_title()**: Generates valid filenames
- Modular HTML generation with professional styling

### UI Components (`src/ui_components.py`)

- **render_report_header_inputs()**: Report configuration section
- **render_dashboard_links_section()**: Dashboard links management
- **render_databases_section()**: Database configuration interface
- **render_analysis_results()**: Results display components

## 🎯 Example Use Cases

1. **Market Research**: Analyze multiple databases like "Companies", "Investors", and "Leaders"
2. **Data Quality Assessment**: Evaluate completeness and reliability across datasets
3. **Business Intelligence**: Generate executive summaries with key metrics
4. **Academic Research**: Create professional reports for research publications

## 🔧 Technical Details

### Data Types Handled

- **Numeric Data**: Counts, percentages, reliability scores
- **Text Data**: Column names, descriptions, categories
- **Missing Data**: Comprehensive null value analysis

### Report Sections

1. **Header**: Title, date, prepared by information
2. **Dashboard Links**: Related visualization links
3. **Macroparameters**: Cross-database summary table
4. **Detailed Analysis**: Per-database breakdowns
5. **Summary**: Automated insights and conclusions

### Styling Features

- Responsive design for all screen sizes
- Professional color scheme and typography
- Interactive hover effects on tables
- Print-friendly layout
- Modern CSS3 styling

## 🤝 Contributing

This project follows Python best practices:

- Modular code organization
- Type hints for better code documentation
- Comprehensive docstrings
- Separation of concerns between UI, logic, and data

## 📝 License

This project is available for use and modification as needed.

## 🆘 Support

For issues or questions:

1. Check that all required fields are filled
2. Ensure CSV files are properly formatted
3. Verify Python and package versions meet requirements

---

**Built with ❤️ using Streamlit**
