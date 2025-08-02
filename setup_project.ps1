# Step 1: Navigate
cd "$HOME\BridgeLoadProject"

# Step 2: Create Virtual Environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Step 3: Install Dependencies
pip install -r requirements.txt

# Step 4: Run Python Script
python bridge_traffic_analysis.py

# Step 5: Initialize Git and Push to GitHub
git init
git add .
git commit -m "Initial commit"
gh repo create BridgeLoadProject --public --source . --remote origin --push
git push -u origin main
