# Python File Management and Data Processing Utility

**Course:** INTE 472 - Scripting Languages  
**Institution:** Kabarak University  
**Department:** Computer Science/Information Technology

## Project Overview

This project is a comprehensive Python utility that demonstrates file management, data processing, and system operations. It integrates multiple Python modules to create, backup, organize, log, and analyze data files automatically.

## Team Members

**Group Members:**
- KINYANJUI NYANJUI NGUGI - INTE/MG/1208/09/22 - (https://github.com/nyanju1)
- NYONGESA MICHELLE ARIRI - INTE/MG/1116/09/22 - (https://github.com/MichelleAriri)
- AMONI SUKI AIMEE - INTE/MG/1546/09/22 - (https://github.com/S-Aimee)
- [OMONDI WESLEY ONDIGO] - INTE/MG/1427/09/22 - (https://github.com/wesleyon4)


## Features

### Main Script (`file_manager.py`)

1. **Project Initialization**
   - Creates a `StudentFiles` folder if it doesn't exist
   - Displays the absolute path of the folder
   - Handles errors gracefully with proper exception handling

2. **File Creation and Writing**
   - Generates date-based filenames 
   - Prompts user to enter five student names
   - Saves data to the StudentFiles folder
   - Displays creation time with success message

3. **File Reading and Information**
   - Reads and displays file contents
   - Shows file size in bytes
   - Displays last modified date and time

4. **Backup and Archiving**
   - Creates backup copies of files with `backup_` prefix
   - Creates an Archive subfolder
   - Moves backup files to the Archive folder
   - Lists all archived files

5. **Logging System**
   - Maintains an `activity_log.txt` file
   - Records all operations with timestamps
   - Logs errors for troubleshooting

6. **Advanced File Operations**
   - Allows users to delete files
   - Logs deletion events
   - Displays remaining files in the folder

### Data Processing Script (`students_report.py`)

1. **JSON Data Reading**
   - Reads student data from `students.json`
   - Handles missing file errors gracefully

2. **Data Processing**
   - Calculates average scores for each student
   - Rounds averages to two decimal places

3. **CSV Report Generation**
   - Creates a `report.csv` file with student data
   - Sorts students by average score (descending)
   - Includes columns: id, name, average

## Required Python Modules

All modules used are part of Python's standard library:
- `os` - Operating system interface
- `sys` - System-specific parameters
- `shutil` - High-level file operations
- `datetime` - Date and time handling
- `json` - JSON data processing
- `csv` - CSV file operations

## Installation

No additional installation required. This project uses only Python standard library modules.

### Prerequisites
- Python 3.6 or higher

## How to Run

### Running the Main File Manager

```bash
python file_manager.py
```

**Follow the prompts to:**
1. Enter five student names when requested
2. Choose whether to delete a file (optional)

### Running the Student Report Generator

```bash
python students_report.py
```

This will:
1. Read data from `students.json`
2. Calculate average scores
3. Generate `report.csv` with sorted results

## Project Structure

```
project-directory/
│
├── file_manager.py           # Main file management script
├── students_report.py        # JSON/CSV data processing script
├── students.json             # Sample student data
├── README.md                 # Project documentation
│
└── StudentFiles/             # Created by the program
    ├── records_YYYY-MM-DD.txt
    ├── activity_log.txt
    └── Archive/
        └── backup_records_YYYY-MM-DD.txt
```

## Sample Output

### File Manager Output
```
============================================================
Python File Management and Data Processing Utility
============================================================

[TASK 1] Initializing Project...
✓ Folder 'StudentFiles' created successfully.
✓ Absolute path: /path/to/StudentFiles

[TASK 2] Creating File...
Enter five student names:
Student 1: Alice
Student 2: Bob
Student 3: Charlie
Student 4: Diana
Student 5: Eve

✓ File 'records_2025-10-31.txt' created successfully at 2025-10-31 14:30:45

...
```

### Student Report Output
```
============================================================
Student Report Generator - JSON to CSV
============================================================

Reading data from 'students.json'...
✓ Successfully loaded data for 5 students
  • Alice (ID: S001): Average = 80.0
  • Bob (ID: S002): Average = 73.33
  ...

✓ Results written to 'report.csv'
```

## Error Handling

The project implements comprehensive error handling:
- File not found errors
- Permission errors
- JSON parsing errors
- General exceptions with informative messages
- All errors are logged to `activity_log.txt`

## Testing

### Test Cases

1. **First Run:** Creates all folders and files
2. **Subsequent Runs:** Works with existing folders
3. **Missing JSON File:** Displays helpful error message
4. **File Deletion:** Safely removes files with confirmation
5. **Invalid Input:** Handles gracefully without crashing

## Key Programming Practices

- **Modular Design:** Functions for each task
- **Clear Comments:** Explaining each section
- **Error Handling:** Try-except blocks throughout
- **User-Friendly:** Clear prompts and messages
- **Logging:** Complete activity tracking
- **Code Readability:** Descriptive variable names

## Submission Details

- **Repository:** (https://github.com/nyanju1/INTE472_PYTHON_FILEMANAGEMENT_GROUP_PROJECT)
- **Date:** 15 November 2025
- **Course:** INTE 472 - Scripting Languages

## License

This project is created for educational purposes as part of the INTE 472 course at Kabarak University.

## Contact

For questions or issues, please contact the team members listed above.