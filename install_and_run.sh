#!/bin/bash

# --- OpenManus 1-Click Install and Run Script ---
# This script is designed to be run on a user's local machine (Linux/macOS)
# It assumes Docker and Docker Compose are already installed.

PROJECT_DIR="$(cd "$(dirname "$0")" && pwd)"
LOG_FILE="$PROJECT_DIR/install_log.txt"

echo "--- Starting OpenManus Setup ---"
echo "Log file: $LOG_FILE"
echo "Project directory: $PROJECT_DIR"

# 1. Check for Docker and Docker Compose
check_dependency() {
    if ! command -v "$1" &> /dev/null
    then
        echo "ERROR: $1 could not be found." | tee -a "$LOG_FILE"
        echo "Please install $1 and try again." | tee -a "$LOG_FILE"
        echo "Exiting setup." | tee -a "$LOG_FILE"
        exit 1
    fi
    echo "$1 is installed." | tee -a "$LOG_FILE"
}

check_dependency docker
check_dependency docker-compose

# 2. Navigate to the project directory
cd "$PROJECT_DIR" || { echo "ERROR: Could not change directory to $PROJECT_DIR. Exiting." | tee -a "$LOG_FILE"; exit 1; }
echo "Navigated to project directory." | tee -a "$LOG_FILE"

# 3. Build and Run with Docker Compose
echo "--- Building and starting Docker containers (This may take a few minutes) ---" | tee -a "$LOG_FILE"
echo "Press Ctrl+C to stop the containers." | tee -a "$LOG_FILE"

# The --build flag ensures the latest code (including the ExtensionGeneratorAgent) is used
docker-compose up --build | tee -a "$LOG_FILE"

# 4. Post-run message (This part will only be reached if the user stops the containers)
echo "--- OpenManus containers stopped ---" | tee -a "$LOG_FILE"
echo "To restart the containers later, run: docker-compose up" | tee -a "$LOG_FILE"
echo "Thank you for using OpenManus!" | tee -a "$LOG_FILE"
