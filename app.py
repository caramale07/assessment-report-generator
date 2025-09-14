"""
Assessment Report Generator - Main Application

A comprehensive tool for generating professional HTML reports from CSV database assessments.
Analyzes data completeness, reliability, and generates detailed statistical summaries.
"""

import streamlit as st
import pandas as pd
import sys
import os

# Add src directory to path for imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.analytics import analyze_dataframe, generate_macroparameters_table
from src.report_generator import generate_html_report, create_filename_from_title
from src.ui_components import (
    render_report_header_inputs,
    render_dashboard_links_section,
    render_databases_section,
    render_analysis_results,
    render_macroparameters_summary,
    show_validation_warnings,
    render_download_section,
    apply_custom_styling
)

# Page configuration
st.set_page_config(
    page_title="Assessment Report Generator", 
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Apply custom styling
apply_custom_styling()

# Main application title
st.title("📊 CSV Database Assessment Report Generator")
st.markdown("""
*Generate comprehensive HTML reports from your CSV database assessments with professional styling and detailed analytics.*
""")

# Render UI sections
report_title, report_date, prepared_by = render_report_header_inputs()
dashboard_links = render_dashboard_links_section()
uploaded_files, database_info = render_databases_section()

# Main report generation logic
if uploaded_files and report_title:
    st.markdown("---")
    st.header("🔍 Analysis & Report Generation")
    
    # Analyze all uploaded databases
    database_analyses = {}
    
    for db_info in database_info:
        if db_info["csv_file"] and db_info["title"]:
            df = pd.read_csv(db_info["csv_file"])
            analysis_data, total_rows = analyze_dataframe(df)
            database_analyses[db_info["title"]] = {
                "analysis_data": analysis_data,
                "total_rows": total_rows,
                "url": db_info["url"]
            }
    
    if database_analyses:
        # Generate macroparameters table
        macro_data = generate_macroparameters_table(database_analyses)
        
        # Display macroparameters summary
        macro_df = pd.DataFrame(macro_data)
        # Ensure string types for display to avoid Arrow conversion issues
        for col in macro_df.columns:
            if col != "Parameters":
                macro_df[col] = macro_df[col].astype(str)
        render_macroparameters_summary(macro_df)
        
        # Display individual database analyses
        for db_name, analysis in database_analyses.items():
            analysis_df = pd.DataFrame(analysis["analysis_data"])
            
            # Ensure proper data types to avoid Arrow conversion issues
            analysis_df = analysis_df.astype({
                "No.": "int64",
                "Column": "string",
                "Total percentage": "string",
                "Positive Share": "int64",
                "Positive Reliability": "string",
                "Negative Share": "int64",
                "Negative Reliability": "string",
                "Reliability Percentage": "string"
            })
            
            data_points = sum(row["Positive Share"] for row in analysis["analysis_data"])
            render_analysis_results(analysis_df, db_name, analysis["total_rows"], data_points)
        
        # Generate and offer HTML download
        html_content = generate_html_report(
            report_title, 
            report_date, 
            prepared_by, 
            dashboard_links,
            database_analyses,
            macro_data
        )
        
        # Create filename from title
        html_filename = create_filename_from_title(report_title)
        
        # Render download section
        render_download_section(html_content, html_filename)
        
    else:
        st.warning("⚠️ Please upload CSV files for all databases and provide titles to generate the HTML report.")

else:
    # Show validation warnings and help text
    show_validation_warnings(uploaded_files, report_title)
    
    if not uploaded_files and not report_title:
        st.markdown("---")
        st.info("""
        ### 📋 Quick Start Guide:
        
        1. **Report Configuration**: Enter a descriptive title, select the date, and specify who prepared the report
        2. **Dashboard Links** (Optional): Add links to related dashboards or visualizations
        3. **Database Configuration**: Add your databases with titles, URLs, and upload their CSV files
        4. **Generate Report**: Once everything is configured, your HTML report will be ready for download
        
        **Example Use Case**: Analyze multiple databases like "Companies", "Investors", and "Leaders" to create a comprehensive market assessment report.
        """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #7f8c8d; padding: 1rem;'>
    <small>Built with ❤️ using Streamlit | Professional Database Assessment Tool</small>
</div>
""", unsafe_allow_html=True)
