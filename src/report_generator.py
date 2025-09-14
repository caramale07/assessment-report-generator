"""
HTML Report Generator Module

This module contains functions for generating professional HTML reports
from database analysis data.
"""

from datetime import date
from typing import List, Dict, Any
import re


def generate_html_report(
    report_title: str, 
    report_date: date, 
    prepared_by: str, 
    dashboard_links: List[Dict[str, str]], 
    database_analyses: Dict[str, Dict[str, Any]], 
    macro_data: List[Dict[str, Any]]
) -> str:
    """
    Generate a complete HTML report with professional styling.
    
    Args:
        report_title (str): Title of the report
        report_date (date): Date of the report
        prepared_by (str): Name of the report preparer
        dashboard_links (List[Dict[str, str]]): List of dashboard links
        database_analyses (Dict[str, Dict[str, Any]]): Analysis results for all databases
        macro_data (List[Dict[str, Any]]): Macroparameters table data
        
    Returns:
        str: Complete HTML report content
    """
    
    # Create HTML structure with professional styling
    html_content = f"""
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>{report_title}</title>
        <style>
            {_get_html_styles()}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>{report_title}</h1>
            <div class="meta-info">
                <strong>Date:</strong> {report_date.strftime('%B %d, %Y')}<br>
                <strong>Prepared by:</strong> {prepared_by}
            </div>
        </div>
    """
    
    # Add dashboard links section if any exist
    html_content += _generate_dashboard_links_section(dashboard_links)
    
    # Add macroparameters table
    html_content += _generate_macroparameters_section(database_analyses, macro_data)
    
    # Add detailed tables for each database
    html_content += _generate_detailed_analysis_sections(database_analyses)
    
    # Add summary section
    html_content += _generate_summary_section(report_title, database_analyses)
    
    html_content += """
    </body>
    </html>
    """
    
    return html_content


def _get_html_styles() -> str:
    """Get the CSS styles for the HTML report."""
    return """
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                line-height: 1.6;
                color: #333;
                max-width: 1200px;
                margin: 0 auto;
                padding: 20px;
                background-color: #f8f9fa;
            }
            .header {
                text-align: center;
                margin-bottom: 30px;
                padding: 20px;
                background: white;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            h1 {
                color: #2c3e50;
                margin-bottom: 10px;
                font-size: 2.5em;
            }
            .meta-info {
                color: #7f8c8d;
                font-size: 1.1em;
                margin: 10px 0;
            }
            .section {
                background: white;
                margin: 20px 0;
                padding: 20px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }
            h2 {
                color: #34495e;
                border-bottom: 3px solid #3498db;
                padding-bottom: 10px;
                margin-bottom: 20px;
            }
            h3 {
                color: #2c3e50;
                margin-top: 25px;
                margin-bottom: 15px;
            }
            table {
                width: 100%;
                border-collapse: collapse;
                margin: 15px 0;
                background: white;
            }
            th, td {
                border: 1px solid #ddd;
                padding: 12px;
                text-align: center;
            }
            th {
                background-color: #3498db;
                color: white;
                font-weight: bold;
            }
            tr:nth-child(even) {
                background-color: #f2f2f2;
            }
            tr:hover {
                background-color: #e8f4f8;
            }
            .dashboard-links {
                margin: 20px 0;
            }
            .dashboard-links a {
                display: inline-block;
                margin: 5px 10px 5px 0;
                padding: 10px 15px;
                background-color: #3498db;
                color: white;
                text-decoration: none;
                border-radius: 5px;
                transition: background-color 0.3s;
            }
            .dashboard-links a:hover {
                background-color: #2980b9;
            }
            .summary {
                background-color: #ecf0f1;
                padding: 20px;
                border-radius: 8px;
                margin-top: 30px;
                line-height: 1.8;
            }
            .column-name {
                text-align: left !important;
                font-weight: 500;
            }
    """


def _generate_dashboard_links_section(dashboard_links: List[Dict[str, str]]) -> str:
    """Generate the dashboard links section if any links exist."""
    if not any(link["title"] and link["url"] for link in dashboard_links):
        return ""
        
    html_content = """
        <div class="section">
            <h2>Dashboard Links</h2>
            <div class="dashboard-links">
    """
    for link in dashboard_links:
        if link["title"] and link["url"]:
            html_content += f'<a href="{link["url"]}" target="_blank">{link["title"]}</a>'
    html_content += """
            </div>
        </div>
    """
    return html_content


def _generate_macroparameters_section(
    database_analyses: Dict[str, Dict[str, Any]], 
    macro_data: List[Dict[str, Any]]
) -> str:
    """Generate the macroparameters summary table section."""
    if not database_analyses:
        return ""
        
    html_content = """
        <div class="section">
            <h2>Macroparameters</h2>
            <table>
                <thead>
                    <tr>
                        <th>Parameters</th>
    """
    
    # Add database column headers
    for db_name in database_analyses.keys():
        html_content += f"<th>{db_name}</th>"
    html_content += "<th>Total</th></tr></thead><tbody>"
    
    # Add macro data rows
    for row in macro_data:
        html_content += "<tr>"
        html_content += f"<td class='column-name'><strong>{row['Parameters']}</strong></td>"
        for db_name in database_analyses.keys():
            html_content += f"<td>{row[db_name]}</td>"
        html_content += f"<td><strong>{row['Total']}</strong></td>"
        html_content += "</tr>"
    
    html_content += "</tbody></table></div>"
    return html_content


def _generate_detailed_analysis_sections(database_analyses: Dict[str, Dict[str, Any]]) -> str:
    """Generate detailed analysis tables for each database."""
    html_content = ""
    
    for db_name, analysis in database_analyses.items():
        html_content += f"""
        <div class="section">
            <h2>{db_name} - Detailed Analysis</h2>
            <table>
                <thead>
                    <tr>
                        <th>No.</th>
                        <th>Column</th>
                        <th>Total percentage</th>
                        <th>Positive Share</th>
                        <th>Positive Reliability</th>
                        <th>Negative Share</th>
                        <th>Negative Reliability</th>
                        <th>Reliability Percentage</th>
                    </tr>
                </thead>
                <tbody>
        """
        
        for row in analysis["analysis_data"]:
            html_content += f"""
                    <tr>
                        <td>{row['No.']}</td>
                        <td class="column-name">{row['Column']}</td>
                        <td>{row['Total percentage']}</td>
                        <td>{row['Positive Share']}</td>
                        <td>{row['Positive Reliability']}</td>
                        <td>{row['Negative Share']}</td>
                        <td>{row['Negative Reliability']}</td>
                        <td>{row['Reliability Percentage']}</td>
                    </tr>
            """
        
        html_content += "</tbody></table></div>"
    
    return html_content


def _generate_summary_section(report_title: str, database_analyses: Dict[str, Dict[str, Any]]) -> str:
    """Generate the summary section with analysis insights."""
    if not database_analyses:
        return ""
        
    total_records = sum(analysis["total_rows"] for analysis in database_analyses.values())
    total_data_points = sum(
        sum(row["Positive Share"] for row in analysis["analysis_data"]) 
        for analysis in database_analyses.values()
    )
    
    # Calculate overall average accuracy
    all_reliabilities = []
    for analysis in database_analyses.values():
        for row in analysis["analysis_data"]:
            rel_str = row["Reliability Percentage"]
            if rel_str != "-":
                all_reliabilities.append(float(rel_str.replace("%", "")))
    
    avg_accuracy = sum(all_reliabilities) / len(all_reliabilities) if all_reliabilities else 0
    
    summary_text = f"""
    This comprehensive assessment of the {report_title.lower()} highlights significant progress in data quality and reliability across {', '.join(database_analyses.keys())}. 
    With {total_records} total records across all databases, the assessment contains a total of {total_data_points:,} data points, 
    maintaining an average data accuracy of {avg_accuracy:.0f}%. The analysis reveals varying levels of completeness across different parameters, 
    with some fields showing excellent coverage while others present opportunities for further data enhancement. 
    The current database structure supports comprehensive analysis and provides valuable insights for data-driven decision making.
    """
    
    return f"""
        <div class="section">
            <h2>Summary</h2>
            <div class="summary">
                {summary_text}
            </div>
        </div>
    """


def create_filename_from_title(title: str) -> str:
    """
    Create a valid filename from the report title using hyphenated convention.
    
    Args:
        title (str): The report title
        
    Returns:
        str: A valid HTML filename
    """
    filename = re.sub(r'[^\w\s-]', '', title.lower())
    filename = re.sub(r'[-\s]+', '-', filename).strip('-')
    return f"{filename}.html"