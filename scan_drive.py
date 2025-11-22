import os
import csv
import argparse

def scan_directory(root_path, output_file):
    data = []
    max_depth = 0

    print(f"Scanning directory: {root_path}...")

    # Walk through the directory
    for dirpath, dirnames, filenames in os.walk(root_path):
        for filename in filenames:
            # Get full path
            full_path = os.path.join(dirpath, filename)
            
            # Get relative path from the root
            try:
                rel_path = os.path.relpath(full_path, root_path)
            except ValueError:
                # Handle cases where paths are on different drives (Windows)
                rel_path = full_path

            # Split the path into parts
            parts = rel_path.split(os.sep)
            
            # Separate folders and file name
            # parts[:-1] are folders, parts[-1] is the filename
            folders = parts[:-1]
            file_name = parts[-1]
            
            if len(folders) > max_depth:
                max_depth = len(folders)
            
            data.append((folders, file_name))

    # Ensure at least one folder column exists (Main Folder)
    max_depth = max(max_depth, 1)

    # Prepare CSV headers
    # 1. Main folder
    # 2. Subfolder 1
    # ...
    # Last. File Name
    
    headers = ["Main Folder"]
    for i in range(1, max_depth):
        headers.append(f"Subfolder {i}")
    headers.append("File Name")
    
    print(f"Found {len(data)} files. Max folder depth: {max_depth}.")
    print(f"Writing to {output_file}...")

    # Write to CSV
    try:
        with open(output_file, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            
            for folders, file_name in data:
                # Create a row with empty strings for missing subfolders
                row = []
                # Fill folders
                for i in range(max_depth):
                    if i < len(folders):
                        row.append(folders[i])
                    else:
                        row.append("")
                
                # Add file name
                row.append(file_name)
                
                writer.writerow(row)
        print("Done!")
    except Exception as e:
        print(f"Error writing CSV: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scan a directory and output subfolders and files to CSV.")
    parser.add_argument("path", nargs='?', help="The path of the folder to scan")
    parser.add_argument("--output", default="output.csv", help="The output CSV filename")
    
    args = parser.parse_args()
    
    if args.path:
        target_path = args.path
    else:
        target_path = input("Enter the folder path to scan: ").strip()
        # Remove quotes if user added them (common when copying paths in Windows)
        if (target_path.startswith('"') and target_path.endswith('"')) or (target_path.startswith("'") and target_path.endswith("'")):
             target_path = target_path[1:-1]

    if not os.path.isdir(target_path):
        print(f"Error: The path '{target_path}' is not a valid directory.")
    else:
        scan_directory(target_path, args.output)
