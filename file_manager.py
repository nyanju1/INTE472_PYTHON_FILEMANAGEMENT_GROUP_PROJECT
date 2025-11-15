"""
Python File Management and Data Processing Utility
Course: INTE 472 - Scripting Languages
Kabarak University
"""

import os
import sys
import shutil
from datetime import datetime

# TASK 1: Project Initialization 
def initialize_project():
    """
    Check and create StudentFiles folder if it doesn't exist.
    Returns the absolute path of the folder.
    """
    folder_name = "StudentFiles"
    
    try:
        # Check if folder exists
        if not os.path.exists(folder_name):
            # Create the folder
            os.mkdir(folder_name)
            print(f"✓ Folder '{folder_name}' created successfully.")
        else:
            print(f"✓ Folder '{folder_name}' already exists.")
        
        # Display absolute path
        abs_path = os.path.abspath(folder_name)
        print(f"✓ Absolute path: {abs_path}")
        return abs_path
    
    except Exception as e:
        # Handle exceptions and terminate gracefully
        print(f"✗ Error creating folder: {e}")
        sys.exit(1)


# TASK 2: File Creation and Writing 
def create_and_write_file():
    """
    Generate a date-based filename, prompt for student names,
    and write them to the file.
    """
    try:
        # Generate filename using current date
        current_date = datetime.now().strftime("%Y-%m-%d")
        filename = f"records_{current_date}.txt"
        filepath = os.path.join("StudentFiles", filename)
        
        # Prompt user for five student names
        print("\nEnter five student names:")
        student_names = []
        for i in range(5):
            name = input(f"Student {i+1}: ")
            student_names.append(name)
        
        # Write names to file
        with open(filepath, 'w') as file:
            for name in student_names:
                file.write(name + '\n')
        
        # Display success message with creation time
        creation_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n✓ File '{filename}' created successfully at {creation_time}")
        
        return filename
    
    except Exception as e:
        print(f"✗ Error creating file: {e}")
        log_activity(f"Error creating file: {e}")
        return None


# TASK 3: Reading and File Information 
def read_and_display_info(filename):
    """
    Read file contents and display file information including size
    and last modified date.
    """
    try:
        filepath = os.path.join("StudentFiles", filename)
        
        # Read and display contents
        print(f"\n--- Contents of {filename} ---")
        with open(filepath, 'r') as file:
            contents = file.read()
            print(contents)
        
        # Display file size in bytes
        file_size = os.path.getsize(filepath)
        print(f"✓ File size: {file_size} bytes")
        
        # Display last modified date
        modified_timestamp = os.path.getmtime(filepath)
        modified_date = datetime.fromtimestamp(modified_timestamp)
        print(f"✓ Last modified: {modified_date.strftime('%Y-%m-%d %H:%M:%S')}")
    
    except Exception as e:
        print(f"✗ Error reading file: {e}")
        log_activity(f"Error reading file: {e}")


# TASK 4: Backup and Archiving 
def backup_and_archive(filename):
    """
    Create a backup copy of the file and move it to Archive folder.
    """
    try:
        filepath = os.path.join("StudentFiles", filename)
        backup_filename = f"backup_{filename}"
        backup_filepath = os.path.join("StudentFiles", backup_filename)
        
        # Create backup copy
        shutil.copy(filepath, backup_filepath)
        print(f"\n✓ Backup created: {backup_filename}")
        
        # Create Archive subfolder if it doesn't exist
        archive_folder = os.path.join("StudentFiles", "Archive")
        if not os.path.exists(archive_folder):
            os.mkdir(archive_folder)
            print(f"✓ Archive folder created")
        
        # Move backup file to Archive folder
        archive_destination = os.path.join(archive_folder, backup_filename)
        shutil.move(backup_filepath, archive_destination)
        print(f"✓ Backup moved to Archive folder")
        
        # List all files in Archive folder
        print("\n--- Files in Archive folder ---")
        archive_files = os.listdir(archive_folder)
        for file in archive_files:
            print(f"  • {file}")
    
    except Exception as e:
        print(f"✗ Error during backup: {e}")
        log_activity(f"Error during backup: {e}")


# TASK 5: Logging System 
def log_activity(message):
    """
    Log activities to activity_log.txt with timestamp.
    """
    try:
        log_file = os.path.join("StudentFiles", "activity_log.txt")
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        # Append to log file
        with open(log_file, 'a') as file:
            file.write(log_entry)
    
    except Exception as e:
        print(f"✗ Error writing to log: {e}")


# TASK 6: Advanced File Operations
def delete_file_option():
    """
    Ask user if they want to delete a file and perform deletion if confirmed.
    """
    try:
        # Ask user if they want to delete a file
        print("\n--- File Deletion ---")
        choice = input("Would you like to delete a file from StudentFiles folder? (Yes/No): ").strip()
        
        if choice.lower() == "yes":
            # Ask for filename
            filename = input("Enter the filename to delete: ").strip()
            filepath = os.path.join("StudentFiles", filename)
            
            # Check if file exists
            if os.path.exists(filepath):
                # Delete the file
                os.remove(filepath)
                print(f"✓ File '{filename}' deleted successfully")
                
                # Log the deletion
                log_activity(f"File '{filename}' deleted successfully")
            else:
                print(f"✗ File '{filename}' not found")
                log_activity(f"Attempted to delete non-existent file: {filename}")
        
        # Display remaining files
        print("\n--- Remaining files in StudentFiles folder ---")
        files = os.listdir("StudentFiles")
        for file in files:
            if os.path.isfile(os.path.join("StudentFiles", file)):
                print(f"  • {file}")
    
    except Exception as e:
        print(f"✗ Error during file deletion: {e}")
        log_activity(f"Error during file deletion: {e}")


# Main program execution
def main():
    """
    Main function to execute all tasks in sequence.
    """
    print("=" * 60)
    print("Python File Management and Data Processing Utility")
    print("=" * 60)
    
    # TASK 1: Initialize project
    print("\n[TASK 1] Initializing Project...")
    initialize_project()
    
    # TASK 2: Create and write file
    print("\n[TASK 2] Creating File...")
    filename = create_and_write_file()
    
    if filename:
        # Log successful creation
        log_activity(f"{filename} created successfully")
        
        # TASK 3: Read and display file info
        print("\n[TASK 3] Reading File Information...")
        read_and_display_info(filename)
        
        # TASK 4: Backup and archive
        print("\n[TASK 4] Backup and Archiving...")
        backup_and_archive(filename)
        
        # Log successful archiving
        log_activity(f"{filename} created and archived successfully")
        
        # TASK 6: Delete file option
        delete_file_option()
    
    print("\n" + "=" * 60)
    print("Program completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()