# 🎓 UniFlow - Student Productivity App

A modern student productivity application built with Python and Streamlit featuring a Kanban board for task management and a GPA visualizer with persistent storage.

## Features

- **📋 Kanban Board**: Drag-and-drop task management with three columns (To Do, In Progress, Done)
- **📊 GPA Visualizer**: Calculate weighted GPA and visualize course performance with bar charts
- **💾 Persistent Storage**: All data saved to SQLite database (survives app restarts)
- **🎨 Modern UI**: Dark mode with purple gradients and smooth animations

## Quick Start

### First Time Setup

```bash
# Make setup script executable and run it
chmod +x setup.sh
bash setup.sh
```

### Running the App

```bash
# Activate virtual environment
source venv/bin/activate

# Launch the app
streamlit run app.py
```

The app will open in your browser at: **http://localhost:8503**

### Stopping the App

Press `Ctrl + C` in the terminal where the app is running.

## Sharing the App

### Option 1: Share as a Zip File

```bash
# Create a zip file (excludes virtual environment and database)
zip -r uniflow-app.zip . -x "venv/*" "*.db" "__pycache__/*" "*.pyc"
```

**Recipients should:**
1. Unzip the file
2. Run `bash setup.sh` to install dependencies
3. Run `streamlit run app.py` to launch

### Option 2: Share via GitHub

```bash
# Initialize git repository
git init

# Create .gitignore
echo "venv/
*.db
__pycache__/
*.pyc
.DS_Store" > .gitignore

# Add and commit files
git add .
git commit -m "Initial commit: UniFlow student productivity app"

# Push to GitHub (create repo on GitHub first)
git remote add origin https://github.com/YOUR_USERNAME/uniflow-app.git
git push -u origin main
```

### Option 3: Deploy Online (Free Hosting)

**Streamlit Cloud (Recommended):**
1. Push your code to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Sign in with GitHub
4. Deploy your app (free tier available)
5. Get a public URL like `https://your-app.streamlit.app`

## Project Structure

```
void-mare/
├── app.py              # Main Streamlit application
├── database.py         # SQLite database operations
├── requirements.txt    # Python dependencies
├── setup.sh           # Setup automation script
├── README.md          # This file
└── uniflow.db         # Database (created on first run)
```

## Requirements

- Python 3.8 or higher
- pip (Python package manager)
- macOS, Linux, or Windows with WSL

## Troubleshooting

**App won't start?**
```bash
# Make sure virtual environment is activated
source venv/bin/activate

# Verify Streamlit is installed
streamlit --version

# If not, reinstall dependencies
pip install -r requirements.txt
```

**Database issues?**
```bash
# Delete database and start fresh
rm uniflow.db

# Restart the app (new database will be created)
streamlit run app.py
```

**Port already in use?**
```bash
# Run on a different port
streamlit run app.py --server.port 8504
```

## Technologies Used

- **Streamlit** - Web framework
- **SQLite** - Database
- **Pandas** - Data manipulation
- **Matplotlib** - Charts and visualization
- **streamlit-sortables** - Drag-and-drop functionality

## License

Free to use and modify for educational purposes.

---

Built with ❤️ for students everywhere! 🎓
