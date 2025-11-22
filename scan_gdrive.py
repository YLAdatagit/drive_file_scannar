import os
import csv
import argparse
import pickle
import re
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# If modifying these scopes, delete the file token.pickle.
SCOPES = ['https://www.googleapis.com/auth/drive.metadata.readonly']

def get_credentials():
    creds = None
    # The file token.pickle stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.pickle'):
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
    
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            if not os.path.exists('credentials.json'):
                print("Error: 'credentials.json' not found.")
                print("Please download your OAuth 2.0 Client ID JSON from Google Cloud Console")
                print("and save it as 'credentials.json' in this directory.")
                return None
            
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save the credentials for the next run
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)

    return creds

def extract_id_from_url(url):
    # Handle full URLs
    match = re.search(r'folders/([-\w]+)', url)
    if match:
        return match.group(1)
    
    match = re.search(r'id=([-\w]+)', url)
    if match:
        return match.group(1)
    
    # Assume the input is the ID itself if it looks like one
    if re.match(r'^[-\w]+$', url):
        return url
        
    return None

def list_files_recursive(service, folder_id, current_path, all_files, max_depth_container):
    """
    Recursively list files in a Google Drive folder.
    """
    page_token = None
    while True:
        try:
            # Query to list files and folders inside the current folder
            # We request 'id', 'name', 'mimeType'
            results = service.files().list(
                q=f"'{folder_id}' in parents and trashed = false",
                pageSize=1000,
                fields="nextPageToken, files(id, name, mimeType)",
                pageToken=page_token
            ).execute()
            
            items = results.get('files', [])
            
            if not items:
                break
            
            print(f"Scanning {len(items)} items in {'/'.join(current_path) if current_path else 'Root'}...")

            for item in items:
                name = item['name']
                item_id = item['id']
                mime_type = item['mimeType']
                
                if mime_type == 'application/vnd.google-apps.folder':
                    # It's a folder, recurse
                    new_path = current_path + [name]
                    list_files_recursive(service, item_id, new_path, all_files, max_depth_container)
                else:
                    # It's a file
                    all_files.append((current_path, name))
                    if len(current_path) > max_depth_container[0]:
                        max_depth_container[0] = len(current_path)
            
            page_token = results.get('nextPageToken')
            if not page_token:
                break
                
        except Exception as e:
            print(f"An error occurred: {e}")
            break

def main():
    parser = argparse.ArgumentParser(description="Scan a Google Drive folder and output to CSV.")
    parser.add_argument("url", nargs='?', help="The Shareable Link or ID of the Google Drive folder")
    parser.add_argument("--output", default="gdrive_output.csv", help="The output CSV filename")
    
    args = parser.parse_args()
    
    # Get target
    if args.url:
        target_input = args.url
    else:
        target_input = input("Enter the Google Drive Folder Link or ID: ").strip()
        if (target_input.startswith('"') and target_input.endswith('"')):
             target_input = target_input[1:-1]

    folder_id = extract_id_from_url(target_input)
    if not folder_id:
        print("Error: Could not extract a valid Folder ID from the input.")
        return

    # Authenticate
    creds = get_credentials()
    if not creds:
        return

    service = build('drive', 'v3', credentials=creds)

    print(f"Starting scan for Folder ID: {folder_id}")
    
    all_files = [] # List of (path_list, filename)
    max_depth_container = [0] # Mutable container to track max depth
    
    # Verify the root folder exists and get its name (optional, but good for verification)
    try:
        root_folder = service.files().get(fileId=folder_id, fields="name").execute()
        print(f"Found folder: {root_folder.get('name')}")
    except Exception as e:
        print(f"Error accessing folder: {e}")
        return

    # Start recursion
    list_files_recursive(service, folder_id, [], all_files, max_depth_container)
    
    max_depth = max(max_depth_container[0], 1)
    
    # Prepare CSV headers
    headers = ["Main Folder"]
    for i in range(1, max_depth):
        headers.append(f"Subfolder {i}")
    headers.append("File Name")
    
    print(f"Found {len(all_files)} files. Max depth: {max_depth}.")
    print(f"Writing to {args.output}...")
    
    try:
        with open(args.output, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(headers)
            
            for folders, file_name in all_files:
                row = []
                for i in range(max_depth):
                    if i < len(folders):
                        row.append(folders[i])
                    else:
                        row.append("")
                row.append(file_name)
                writer.writerow(row)
        print("Done!")
    except Exception as e:
        print(f"Error writing CSV: {e}")

if __name__ == "__main__":
    main()
