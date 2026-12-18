# 1. Clone and go into frontend
git clone <your-repo-url>
cd my-project\frontend

# 2. Create their own virtual environment & install packages
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
