# 🏏 Cricket IPL Analytics - Project Information

## 📁 Project Structure

```
Data analytics/
├── src/
│   ├── enhanced_dashboard.py   # Main dashboard (run this)
│   └── analytics.py             # Analytics functions
│
├── data/
│   ├── players_stats_enhanced.csv  # 75 players (2022-2023)
│   ├── matches_data.csv            # Match records
│   ├── teams_info.csv              # Team info
│   └── venues_data.csv             # Venue data
│
├── venv/                        # Virtual environment
│
├── README.md                    # Main documentation
├── QUICK_START.md              # Quick start guide
├── ENHANCED_DASHBOARD_GUIDE.md # Feature guide
├── STATUS.md                   # Project status
├── PROJECT_INFO.md             # This file
└── requirements.txt            # Dependencies
```

## 🚀 How to Run

```bash
# 1. Activate virtual environment
source venv/bin/activate

# 2. Run dashboard
streamlit run src/enhanced_dashboard.py --server.port 8502

# 3. Open browser
http://localhost:8502
```

## 📊 What's Included

### Files (Essential Only)
- ✅ **2 Python files**: Dashboard + Analytics
- ✅ **4 Data files**: Players, Matches, Teams, Venues
- ✅ **4 Documentation files**: README, Quick Start, Guide, Status
- ✅ **1 Requirements file**: All dependencies

### Features
- 📊 Performance Overview with Win Predictor
- 👤 Player Deep Dive with Predictions
- 🏏 Team Analytics & Comparisons
- 📈 Advanced Charts (Heatmaps, Timelines)
- 📥 Downloads (CSV, Excel, PNG)

### Data
- 75 players across 2 seasons (2022, 2023)
- 10 IPL teams
- 70+ matches
- Complete statistics

## 🎯 Key Features

1. **Smart Search** - Find players instantly
2. **Multi-Season** - Compare 2022 vs 2023
3. **Predictions** - Statistical performance forecasts
4. **Interactive Charts** - Customizable visualizations
5. **Export Options** - Download data and charts

## 🛠️ Tech Stack

- Streamlit (Web framework)
- Pandas (Data processing)
- Plotly (Visualizations)
- NumPy (Calculations)
- Matplotlib/Seaborn (Plotting)
- Kaleido (Chart export)
- OpenPyXL (Excel export)

## 📝 Quick Commands

```bash
# Start dashboard
streamlit run src/enhanced_dashboard.py --server.port 8502

# Install dependencies
pip install -r requirements.txt

# Check Python version
python --version  # Should be 3.12+
```

## 🎨 Dashboard Tabs

1. **Enhanced Overview** - Win predictor, charts, predictions
2. **Player Deep Dive** - Individual player analysis
3. **Team Analytics** - Team comparisons
4. **Advanced Charts** - Heatmaps and timelines
5. **Downloads** - Export data

## 📈 Prediction Formula

```
Predicted Runs = (Average × 50%) + (Recent Form × 30%) + (Strike Rate × 20%)
```

## 🔧 Troubleshooting

### Dashboard won't start?
```bash
source venv/bin/activate
pip install -r requirements.txt
streamlit run src/enhanced_dashboard.py --server.port 8502
```

### Data not loading?
Check that all files exist in `data/` folder:
- players_stats_enhanced.csv
- matches_data.csv
- teams_info.csv
- venues_data.csv

### Charts not downloading?
```bash
pip install kaleido
```

## 📚 Documentation

- **README.md** - Complete project documentation
- **QUICK_START.md** - Get started in 5 minutes
- **ENHANCED_DASHBOARD_GUIDE.md** - All features explained
- **STATUS.md** - Current project status

## ✨ Clean & Simple

This project now contains only essential files:
- No API files (not needed)
- No extra dashboards (only enhanced)
- No setup scripts (not needed)
- No Power BI files (not needed)
- Clean and focused!

---

**Everything you need, nothing you don't!** 🏏
