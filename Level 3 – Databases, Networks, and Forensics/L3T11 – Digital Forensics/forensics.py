# Practical Task 11

import os
import pprint
from datetime import datetime

def get_file_metadata(filepath):
    """
    The function takes a file path as input and returns a dictionary
    containing the file's metadata and then extracted using the os module.
    """
    if not os.path.exists(filepath):
        return {"error": f"File '{filepath}' does not exist."}

    stat_info = os.stat(filepath)

    metadata = {
        "File Name": os.path.basename(filepath),
        "File Path": os.path.abspath(filepath),
        "File Extension": os.path.splitext(filepath)[1],
        "File Size (bytes)": stat_info.st_size,
        "Creation Time": datetime.fromtimestamp(stat_info.st_ctime).strftime("%Y-%m-%d %H:%M:%S"),
        "Last Modified Time": datetime.fromtimestamp(stat_info.st_mtime).strftime("%Y-%m-%d %H:%M:%S"),
        "Last Accessed Time": datetime.fromtimestamp(stat_info.st_atime).strftime("%Y-%m-%d %H:%M:%S"),
        "Is Directory": os.path.isdir(filepath),
        "Is File": os.path.isfile(filepath),
        "Permissions (octal)": oct(stat_info.st_mode)[-3:],
    }
    return metadata

def main():
    filepath = input("Enter the path of the file you want to analyse: ").strip().strip('"').strip("'")
    metadata = get_file_metadata(filepath)
    print("\n---------- Extracted File Metadata ----------\n")
    pprint.pprint(metadata)

if __name__ == "__main__":
    main()

