"""
TASK 7: JSON and CSV Data Processing
Course: INTE 472 - Scripting Languages
Kabarak University
"""

import json
import csv
import os
import sys

def process_student_data():
    """
    Read student data from JSON file, calculate averages,
    and write results to CSV file sorted by average (descending).
    """
    
    json_filename = "students.json"
    csv_filename = "report.csv"
    
    try:
        # Check if JSON file exists
        if not os.path.exists(json_filename):
            print(f"Error: '{json_filename}' not found.")
            print("Please create the file with student data before running this script.")
            sys.stdout.flush()
            return
        
        # Read JSON file
        print(f"Reading data from '{json_filename}'...")
        sys.stdout.flush()
        with open(json_filename, 'r') as json_file:
            students_data = json.load(json_file)
        
        print(f"Successfully loaded data for {len(students_data)} students")
        sys.stdout.flush()
        
        # Calculate average scores for each student
        results = []
        for student in students_data:
            student_id = student['id']
            name = student['name']
            scores = student['scores']
            
            # Compute average rounded to 2 decimal places
            average = round(sum(scores) / len(scores), 2)
            
            results.append({
                'id': student_id,
                'name': name,
                'average': average
            })
            
            print(f"  - {name} (ID: {student_id}): Average = {average}")
            sys.stdout.flush()
        
        # Sort by average in descending order
        results.sort(key=lambda x: x['average'], reverse=True)
        print("\nData sorted by average (descending)")
        sys.stdout.flush()
        
        # Write results to CSV file
        with open(csv_filename, 'w', newline='') as csv_file:
            fieldnames = ['id', 'name', 'average']
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            
            # Write header
            writer.writeheader()
            
            # Write data rows
            for row in results:
                writer.writerow(row)
        
        print(f"Results written to '{csv_filename}'")
        sys.stdout.flush()
        
        # Display summary
        print("\n--- Student Report Summary (Sorted by Average) ---")
        print(f"{'ID':<10} {'Name':<15} {'Average':<10}")
        print("-" * 35)
        for student in results:
            print(f"{student['id']:<10} {student['name']:<15} {student['average']:<10}")
        
        print("\nReport generation completed successfully!")
        sys.stdout.flush()
    
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON format in '{json_filename}'")
        print(f"   Details: {e}")
        sys.stdout.flush()
    
    except KeyError as e:
        print(f"Error: Missing required field {e} in student data")
        sys.stdout.flush()
    
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.stdout.flush()


def main():
    """
    Main function to execute student report generation.
    """
    print("=" * 60)
    print("Student Report Generator - JSON to CSV")
    print("=" * 60)
    print()
    sys.stdout.flush()
    
    process_student_data()
    
    print("\n" + "=" * 60)
    sys.stdout.flush()


if __name__ == "__main__":
    main()