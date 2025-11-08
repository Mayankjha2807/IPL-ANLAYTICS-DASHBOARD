# 🏏 Cricket IPL Analytics Dashboard

A comprehensive cricket analytics dashboard built with Streamlit, featuring player statistics, team comparisons, performance predictions, and interactive visualizations.

## 🚀 Quick Start

### 1. Activate Virtual Environment
```bash
source venv/bin/activate
```

### 2. Run the Dashboard
```bash
streamlit run src/enhanced_dashboard.py --server.port 8502
```

### 3. Open in Browser
```
http://localhost:8502
```

## ✨ Features

### 📊 Performance Overview
- Match win probability predictor
- Team vs team comparison
- Interactive performance charts
- Statistical predictions with explanations

### 👤 Player Deep Dive
- Detailed player statistics
- Performance predictions using weighted formula
- Player avatars and profiles
- Season-by-season analysis

### 🏏 Team Analytics
- Multi-team comparison
- Aggregated team statistics
- Performance metrics visualization

### 📈 Advanced Charts
- Customizable performance heatmaps
- Timeline progression charts
- Player selection controls
- Venue-specific analysis

### 📥 Downloads & Export
- CSV exports (Players, Matches, Teams)
- Excel package with multiple sheets
- PNG chart downloads
- Summary statistics

## 📊 Data

### Available Data
- **75 players** across 2 seasons (2022, 2023)
- **10 IPL teams**: MI, CSK, RCB, KKR, DC, RR, PBKS, SRH, GT, LSG
- **70+ matches** with venue information
- Complete statistics: runs, wickets, strike rates, averages, catches

### Data Files
```
data/
├── players_stats_enhanced.csv  # Player statistics with avatars
├── matches_data.csv            # Match records
├── teams_info.csv              # Team information
└── venues_data.csv             # Venue details
```

## 🎯 Prediction Methodology

### Player Performance Prediction
```
Predicted Runs = (Average × 50%) + (Recent Form × 30%) + (Strike Rate Impact × 20%)
```

**Components:**
- **Average (50%)**: Player's batting average - most reliable indicator
- **Recent Form (30%)**: Simulated recent performance trend
- **Strike Rate (20%)**: Aggressive batting capability

### Win Probability
```
Team Score = (Total Runs × 0.3) + (Wickets × 0.2) + (Wins × 0.3) + (Strike Rate × 0.2)
Win Probability = Team1 Score / (Team1 Score + Team2 Score) × 100%
```

## 🛠️ Technical Stack

### Core Technologies
- **Streamlit**: Web framework
- **Pandas**: Data manipulation
- **Plotly**: Interactive visualizations
- **NumPy**: Numerical operations

### Additional Libraries
- **Matplotlib & Seaborn**: Statistical plotting
- **Kaleido**: Chart export to PNG
- **OpenPyXL**: Excel file generation

## 📁 Project Structure

```
Data analytics/
├── src/
│   ├── enhanced_dashboard.py   # Main dashboard application
│   └── analytics.py             # Analytics engine
│
├── data/
│   ├── players_stats_enhanced.csv
│   ├── matches_data.csv
│   ├── teams_info.csv
│   └── venues_data.csv
│
├── venv/                        # Virtual environment
│
├── README.md                    # This file
├── QUICK_START.md              # Quick start guide
├── ENHANCED_DASHBOARD_GUIDE.md # Detailed feature guide
├── STATUS.md                   # Project status
└── requirements.txt            # Python dependencies
```

## 🎨 Dashboard Sections

### 1. Enhanced Overview
- Win probability predictor
- Performance charts
- Prediction methodology explanation

### 2. Player Deep Dive
- Individual player analysis
- Performance predictions
- Detailed statistics

### 3. Team Analytics
- Team comparisons
- Aggregated metrics
- Performance visualization

### 4. Advanced Charts
- Customizable heatmaps
- Timeline charts
- Player selection controls

### 5. Downloads
- Data export options
- Chart downloads
- Summary reports

## 🔧 Installation

### Prerequisites
- Python 3.12+
- pip package manager

### Setup
```bash
# Create virtual environment (if not exists)
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install streamlit pandas plotly numpy matplotlib seaborn openpyxl kaleido
```

## 📊 Usage Examples

### Filter by Season
Use the sidebar to select 2022 or 2023 season data.

### Search Players
Type any player name in the search bar to find their statistics instantly.

### Compare Teams
Select two teams in the win predictor to see probability analysis.

### Customize Charts
In Advanced Charts, adjust the number of players and sorting criteria.

### Export Data
Go to Downloads tab to export data in CSV or Excel format.

## 🎯 Key Metrics

### Player Metrics
- Runs Scored
- Batting Average
- Strike Rate
- Centuries & Fifties
- Wickets Taken
- Economy Rate
- Catches

### Team Metrics
- Total Runs
- Total Wickets
- Average Strike Rate
- Win Probability

## 📈 Performance

- **Load Time**: ~3 seconds
- **Data Size**: ~15KB total
- **Memory Usage**: ~150MB
- **Browser**: Chrome, Firefox, Safari, Edge

## 🌟 Features Highlight

### Smart Search
Real-time player search with avatars and instant results.

### Multi-Season Support
Compare player performance across 2022 and 2023 seasons.

### Interactive Predictions
Statistical predictions with clear methodology explanations.

### Customizable Charts
Adjust player count, sorting, and visualization parameters.

### Complete Export
Download data as CSV, Excel, or save charts as PNG.

## 📝 Notes

- All data is stored locally in CSV files
- No API or internet connection required
- Predictions are statistical estimates based on historical data
- Player avatars generated using UI Avatars API

## 🔄 Updates

To update player data:
1. Edit CSV files in `data/` directory
2. Restart the dashboard
3. Data will reload automatically

## 🎓 Documentation

- **QUICK_START.md**: Get started in 5 minutes
- **ENHANCED_DASHBOARD_GUIDE.md**: Complete feature documentation
- **STATUS.md**: Current project status

## 🏆 Credits

Built with Streamlit, Plotly, and Pandas for cricket analytics enthusiasts.

## 📞 Support

For issues or questions:
1. Check documentation files
2. Review error messages in terminal
3. Verify all data files exist in `data/` folder

---

**Enjoy your cricket analytics!** 🏏
