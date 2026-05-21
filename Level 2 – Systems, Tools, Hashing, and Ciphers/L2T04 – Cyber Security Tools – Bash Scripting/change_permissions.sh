#!/bin/bash

if [ -z "$1" ]; then
	echo "Usage: $0 <folder_path>"
	exit 1
fi

FOLDER="$1"

if [ ! -d "FOLDER" ]; then
	echo "Error: '$FOLDER' is not a valid directory."
	exit 1
fi

chmod 644 "$FOLDER"/*

echo "Permissions changed to -rw-r--r- (644) for all objects in 'FOLDER'."

