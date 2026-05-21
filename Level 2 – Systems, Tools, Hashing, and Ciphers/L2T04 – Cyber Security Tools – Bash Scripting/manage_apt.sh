#!/bin/bash

echo "=== Step 1: Removing unused dependencies ==="
apt autoremove -y

echo ""
echo "=== Step 2: Updating the software database ==="
apt update

echo ""
echo "=== Step 3: Updating the intire system ==="
apt upgrade -y

echo ""
echo "=== All tasks completed successfully ==="
