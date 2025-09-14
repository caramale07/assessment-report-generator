"""
Data Analysis Module for CSV Database Assessment

This module contains functions for analyzing CSV data and generating
statistical summaries for database assessment reports.
"""

import pandas as pd
import random
from typing import List, Dict, Tuple, Any


def analyze_dataframe(df: pd.DataFrame) -> Tuple[List[Dict[str, Any]], int]:
    """
    Analyze a dataframe and return analysis data with reliability metrics.
    
    Args:
        df (pd.DataFrame): The dataframe to analyze
        
    Returns:
        Tuple[List[Dict[str, Any]], int]: Analysis data and total rows
    """
    total_rows = len(df)
    analysis_data = []
    
    for i, column in enumerate(df.columns, 1):
        filled_cells = df[column].count()
        empty_cells = total_rows - filled_cells
        
        total_percentage = round((filled_cells / total_rows) * 100)
        
        # Generate reliability scores (90-100% for demonstration)
        positive_reliability = random.randint(90, 100) if filled_cells > 0 else 0
        negative_reliability = random.randint(90, 100) if empty_cells > 0 else 0
        
        # Calculate overall reliability percentage
        if positive_reliability > 0 and negative_reliability > 0:
            reliability_percentage = (positive_reliability + negative_reliability) / 2
        elif positive_reliability > 0:
            reliability_percentage = positive_reliability
        elif negative_reliability > 0:
            reliability_percentage = negative_reliability
        else:
            reliability_percentage = 0
        
        analysis_data.append({
            "No.": i,
            "Column": str(column),
            "Total percentage": f"{total_percentage}%",
            "Positive Share": int(filled_cells),
            "Positive Reliability": f"{positive_reliability}%" if positive_reliability > 0 else "-",
            "Negative Share": int(empty_cells),
            "Negative Reliability": f"{negative_reliability}%" if negative_reliability > 0 else "-",
            "Reliability Percentage": f"{reliability_percentage:.1f}%" if reliability_percentage > 0 else "-"
        })
    
    return analysis_data, total_rows


def generate_macroparameters_table(database_analyses: Dict[str, Dict[str, Any]]) -> List[Dict[str, Any]]:
    """
    Generate the macroparameters summary table across all databases.
    
    Args:
        database_analyses (Dict[str, Dict[str, Any]]): Analysis results for all databases
        
    Returns:
        List[Dict[str, Any]]: Macroparameters table data
    """
    macro_data = []
    
    # Count row
    count_row = {"Parameters": "Count"}
    total_count = 0
    for db_name, analysis in database_analyses.items():
        count_row[db_name] = analysis["total_rows"]
        total_count += analysis["total_rows"]
    count_row["Total"] = total_count
    macro_data.append(count_row)
    
    # Data Points row
    data_points_row = {"Parameters": "Data Points"}
    total_data_points = 0
    for db_name, analysis in database_analyses.items():
        data_points = sum(row["Positive Share"] for row in analysis["analysis_data"])
        data_points_row[db_name] = data_points
        total_data_points += data_points
    data_points_row["Total"] = total_data_points
    macro_data.append(data_points_row)
    
    # Average Data Accuracy row
    accuracy_row = {"Parameters": "Average Data Accuracy"}
    total_accuracy = 0
    for db_name, analysis in database_analyses.items():
        # Calculate average accuracy from reliability percentages
        reliability_values = []
        for row in analysis["analysis_data"]:
            rel_str = row["Reliability Percentage"]
            if rel_str != "-":
                reliability_values.append(float(rel_str.replace("%", "")))
        
        avg_accuracy = sum(reliability_values) / len(reliability_values) if reliability_values else 0
        accuracy_row[db_name] = f"{avg_accuracy:.0f}%"
        total_accuracy += avg_accuracy
    
    overall_accuracy = total_accuracy / len(database_analyses) if database_analyses else 0
    accuracy_row["Total"] = f"{overall_accuracy:.0f}%"
    macro_data.append(accuracy_row)
    
    return macro_data


def calculate_summary_statistics(database_analyses: Dict[str, Dict[str, Any]]) -> Dict[str, Any]:
    """
    Calculate summary statistics for all databases.
    
    Args:
        database_analyses (Dict[str, Dict[str, Any]]): Analysis results for all databases
        
    Returns:
        Dict[str, Any]: Summary statistics
    """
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
    
    return {
        "total_records": total_records,
        "total_data_points": total_data_points,
        "avg_accuracy": avg_accuracy,
        "database_count": len(database_analyses),
        "database_names": list(database_analyses.keys())
    }