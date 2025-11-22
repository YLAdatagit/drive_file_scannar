# Google Drive Folder Scanner

This tool scans a Google Drive folder (via a Shareable Link) and outputs the file structure to a CSV file.

## Prerequisites

1.  **Python Libraries**:
    Install the required libraries:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Google Cloud Project & Credentials**:
    To access your Google Drive, you need to create a project in the Google Cloud Console and enable the Drive API.

    **Steps:**
    1.  Go to the [Google Cloud Console](https://console.cloud.google.com/).
    2.  Create a **New Project**.
    3.  Search for **"Google Drive API"** and **Enable** it.
    4.  Go to **Credentials** -> **Create Credentials** -> **OAuth client ID**.
    5.  If prompted, configure the **OAuth consent screen**:
        -   User Type: **External** (unless you have a G Suite organization).
        -   App Name: "Drive Scanner" (or anything).
        -   Add your email as a **Test User** (Important! Otherwise, you can't log in).
    6.  For Application type, choose **Desktop app**.
    7.  Click **Create** and then **Download JSON**.
    8.  **Rename** the downloaded file to `credentials.json` and place it in this folder (`D:\github\drive_file_scanner`).

## Usage

1.  **Run the script**:
    ```bash
    python scan_gdrive.py
    ```

2.  **Authenticate**:
    -   The first time you run it, a browser window will open asking you to log in to your Google account.
    -   Allow the application to access your Drive metadata.
    -   This will create a `token.pickle` file for future runs.

3.  **Enter the Link**:
    -   Paste the Google Drive folder link when prompted.
    -   Example: `https://drive.google.com/drive/folders/1A2B3C...`

4.  **Check Output**:
    -   The script will generate `gdrive_output.csv`.

## Troubleshooting

-   **"App isn't verified" warning**: Since you created this app yourself, Google will show a warning. Click "Advanced" -> "Go to Drive Scanner (unsafe)" to proceed.
-   **403 Forbidden**: Make sure you added your email as a "Test User" in the OAuth Consent Screen configuration.
