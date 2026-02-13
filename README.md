# Multi-Modal Fake Content Detection System

This project is a full-stack application designed to detect fake content across Text, URLs, Images, and Videos using a heuristic-based inference engine.

## Prerequisites

- **Python 3.8+**
- **Node.js & npm**

## Setup & Execution

### The Easy Way (Windows)

Simply double-click the `run_project.bat` file in his folder.

It will automatically:
1. Install necessary dependencies for both Backend and Frontend.
2. Start the Backend server in one window.
3. Start the Frontend application in another window.

After running it, open your browser to: `http://localhost:5173`

### Manual Setup (If the script doesn't work)

**1. Start the Backend**
```bash
cd backend
python -m pip install -r requirements.txt
python -m pip install python-multipart
python main.py
```

**2. Start the Frontend**
```bash
cd frontend
npm install
npm run dev
```

The frontend will run at `http://localhost:5173`. Open this URL in your browser.

## Features

- **Text Analysis**: Detects suspicious keywords like "free money", "urgent", etc.
- **URL Verification**: Checks for known malicious domains and suspicious patterns.
- **Image/Video Analysis**: Simulates detection based on metadata/filenames (e.g., filenames containing "deepfake" will be flagged).
- **Dynamic Hotspots**: UI updates with "Authentic" (Green) or "Fake" (Red) badges based on analysis.

## Note

This is a demonstration project using mock/heuristic logic. Specific keywords and filenames trigger the "Fake" detection for easy testing.
