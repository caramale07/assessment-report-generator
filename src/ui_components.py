"""
UI Components Module

This module contains reusable Streamlit UI components for the assessment report generator.
"""

import streamlit as st
from datetime import datetime
from typing import List, Dict, Any, Tuple


def render_report_header_inputs() -> Tuple[str, datetime.date, str]:
    """
    Render the report header input section.
    
    Returns:
        Tuple[str, datetime.date, str]: report_title, report_date, prepared_by
    """
    st.markdown("---")
    st.header("📊 Report Configuration")
    st.markdown("*Configure the basic information for your assessment report*")
    
    # Report basic information
    col1, col2 = st.columns(2)
    with col1:
        report_title = st.text_input(
            "Report Title", 
            placeholder="e.g., Longevity Real Estate Database Assessment",
            help="This will be used as the report title and filename"
        )
        prepared_by = st.text_input(
            "Prepared By", 
            placeholder="e.g., Data Analysis Team",
            help="Name or team responsible for the report"
        )

    with col2:
        report_date = st.date_input(
            "Report Date", 
            value=datetime.now().date(),
            help="Date when the report was generated"
        )
    
    return report_title, report_date, prepared_by


def render_dashboard_links_section() -> List[Dict[str, str]]:
    """
    Render the dashboard links input section.
    
    Returns:
        List[Dict[str, str]]: List of dashboard links with title and url
    """
    st.markdown("---")
    st.header("🔗 Dashboard Links")
    st.markdown("*Add links to related dashboards and visualizations*")
    
    # Initialize session state for dashboard links
    if 'dashboard_links' not in st.session_state:
        st.session_state.dashboard_links = [{"title": "", "url": ""}]

    # Render each dashboard link input
    for i, link in enumerate(st.session_state.dashboard_links):
        with st.container():
            col1, col2, col3 = st.columns([3, 3, 1])
            
            with col1:
                st.session_state.dashboard_links[i]["title"] = st.text_input(
                    f"Dashboard {i+1} Title", 
                    value=link["title"], 
                    key=f"dash_title_{i}",
                    placeholder="e.g., Sales Dashboard"
                )
            
            with col2:
                st.session_state.dashboard_links[i]["url"] = st.text_input(
                    f"Dashboard {i+1} URL", 
                    value=link["url"], 
                    key=f"dash_url_{i}",
                    placeholder="https://example.com/dashboard"
                )
            
            with col3:
                st.write("")  # Spacing
                if st.button("🗑️", key=f"remove_dash_{i}", help="Remove this dashboard link") and len(st.session_state.dashboard_links) > 1:
                    st.session_state.dashboard_links.pop(i)
                    st.rerun()

    # Add new dashboard button
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("➕ Add Dashboard Link", type="secondary"):
            st.session_state.dashboard_links.append({"title": "", "url": ""})
            st.rerun()
    
    return st.session_state.dashboard_links


def render_databases_section() -> Tuple[List[Any], List[Dict[str, Any]]]:
    """
    Render the databases input section.
    
    Returns:
        Tuple[List[Any], List[Dict[str, Any]]]: uploaded_files, database_info
    """
    st.markdown("---")
    st.header("🗄️ Database Configuration")
    st.markdown("*Configure databases for analysis - add title, URL, and upload CSV data*")
    
    # Initialize session state for databases
    if 'databases' not in st.session_state:
        st.session_state.databases = [{"title": "", "url": "", "csv_file": None}]

    uploaded_files = []
    database_info = []

    # Render each database input
    for i, db in enumerate(st.session_state.databases):
        with st.container():
            st.markdown(f"**Database {i+1}**")
            
            # Database title and URL inputs
            col1, col2, col3 = st.columns([2, 2, 1])
            
            with col1:
                db_title = st.text_input(
                    f"Database {i+1} Title", 
                    value=db["title"], 
                    key=f"db_title_{i}",
                    placeholder="e.g., Companies Database"
                )
                st.session_state.databases[i]["title"] = db_title
            
            with col2:
                db_url = st.text_input(
                    f"Database {i+1} URL", 
                    value=db["url"], 
                    key=f"db_url_{i}",
                    placeholder="https://example.com/database"
                )
                st.session_state.databases[i]["url"] = db_url
            
            with col3:
                st.write("")  # Spacing
                if st.button("🗑️", key=f"remove_db_{i}", help="Remove this database") and len(st.session_state.databases) > 1:
                    st.session_state.databases.pop(i)
                    st.rerun()
            
            # CSV file upload for each database
            csv_file = st.file_uploader(
                f"📁 Upload CSV for {db_title if db_title else f'Database {i+1}'}", 
                type="csv", 
                key=f"csv_{i}",
                help="Upload the CSV file containing the database data to analyze"
            )
            
            if csv_file:
                uploaded_files.append(csv_file)
                database_info.append({
                    "title": db_title,
                    "url": db_url,
                    "csv_file": csv_file,
                    "index": i
                })
            
            st.markdown("---")  # Visual separator between databases

    # Add new database button
    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        if st.button("➕ Add Database", type="secondary"):
            st.session_state.databases.append({"title": "", "url": "", "csv_file": None})
            st.rerun()
    
    return uploaded_files, database_info


def render_analysis_results(analysis_df, db_name: str, total_rows: int, data_points: int):
    """
    Render analysis results for a single database.
    
    Args:
        analysis_df: DataFrame containing analysis results
        db_name (str): Name of the database
        total_rows (int): Total number of rows
        data_points (int): Total number of data points
    """
    st.subheader(f"📈 {db_name} - Analysis Results")
    
    # Metrics
    col1, col2 = st.columns(2)
    with col1:
        st.metric("📊 Number of Rows", f"{total_rows:,}")
    with col2:
        st.metric("🔢 Data Points", f"{data_points:,}")
    
    # Analysis table
    st.dataframe(analysis_df, use_container_width=True)


def render_macroparameters_summary(macro_df):
    """
    Render the macroparameters summary table.
    
    Args:
        macro_df: DataFrame containing macroparameters data
    """
    st.markdown("---")
    st.header("📋 Macroparameters Summary")
    st.markdown("*Overview of key metrics across all databases*")
    
    st.dataframe(macro_df, use_container_width=True)


def show_validation_warnings(uploaded_files: List[Any], report_title: str):
    """
    Show validation warnings for incomplete form data.
    
    Args:
        uploaded_files (List[Any]): List of uploaded files
        report_title (str): Report title
    """
    if uploaded_files and not report_title:
        st.warning("⚠️ Please provide a report title to generate the HTML report.")
    elif not uploaded_files:
        st.info("📝 Please upload CSV files for your databases and provide titles to generate the report.")


def render_download_section(html_content: str, html_filename: str):
    """
    Render the download section with the HTML report button.
    
    Args:
        html_content (str): Generated HTML content
        html_filename (str): Filename for the HTML report
    """
    st.markdown("---")
    st.header("📄 Download Report")
    st.markdown("*Your comprehensive assessment report is ready*")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.download_button(
            label="📥 Download HTML Report",
            data=html_content,
            file_name=html_filename,
            mime="text/html",
            type="primary",
            use_container_width=True
        )
        
        st.success("✅ Report generated successfully!")


def apply_custom_styling():
    """Apply custom CSS styling to improve the UI appearance."""
    st.markdown("""
    <style>
        /* Main container styling */
        .main {
            padding: 2rem;
        }
        
        /* Custom header styling */
        .stApp > header {
            background-color: transparent;
        }
        
        /* Section dividers */
        hr {
            margin: 2rem 0;
            border: none;
            height: 2px;
            background: linear-gradient(90deg, #3498db, #2ecc71);
        }
        
        /* File uploader styling */
        .stFileUploader > div {
            border: 2px dashed #3498db;
            border-radius: 10px;
            padding: 1rem;
        }
        
        /* Button styling */
        .stButton > button {
            border-radius: 5px;
            transition: all 0.3s;
        }
        
        /* Metric styling */
        .metric-container {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 1rem;
            border-radius: 10px;
            margin: 0.5rem 0;
        }
        
        /* Success message styling */
        .stSuccess {
            background-color: #d4edda;
            border: 1px solid #c3e6cb;
            border-radius: 5px;
        }
        
        /* Warning message styling */
        .stWarning {
            background-color: #fff3cd;
            border: 1px solid #ffeaa7;
            border-radius: 5px;
        }
        
        /* Info message styling */
        .stInfo {
            background-color: #d1ecf1;
            border: 1px solid #b8daff;
            border-radius: 5px;
        }
    </style>
    """, unsafe_allow_html=True)