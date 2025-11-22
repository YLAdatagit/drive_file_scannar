# Drive File Scanner

This Python script scans a specified directory (recursively) and outputs a CSV file listing all files with their folder structure split into columns.

## Features

- Scans all subfolders and files.
- Outputs a CSV with columns: `Main Folder`, `Subfolder 1`, `Subfolder 2`, ..., `File Name`.
- Dynamically adjusts columns based on the deepest folder structure found.
- Handles paths with spaces and special characters (UTF-8).

## Usage

1.  **Run the script:**

    ```bash
    python scan_drive.py
    ```

2.  **Enter the folder path:**
    When prompted, paste the full path to the folder you want to scan (e.g., your Google Drive folder path).
    
    Example: `C:\Users\YourName\Google Drive`

3.  **Check the output:**
    The script will generate `output.csv` in the same directory (or you can specify an output file).

### Command Line Arguments

You can also run it with arguments:

```bash
python scan_drive.py "C:\Path\To\Scan" --output "my_files.csv"
```
