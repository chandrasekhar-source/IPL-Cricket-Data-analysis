# IPL Cricket Analytics Dashboard

An interactive IPL Cricket Analytics Dashboard built using Python, Pandas, NumPy, and Streamlit. This project analyzes IPL match and ball-by-ball datasets to explore team performance, player statistics, toss decisions, venue trends, and season-wise insights.

## Project Overview

The IPL Cricket Analytics Dashboard transforms historical IPL cricket data into meaningful statistics and interactive visualizations.

Users can explore different aspects of IPL matches through a Streamlit web application.

## Features

### 1. Overview
- Overall IPL statistics
- Total matches and seasons
- General tournament insights

### 2. Team Analysis
- Team participation
- Team wins
- Team performance comparison
- Win percentage analysis

### 3. Player Analysis
- Top run scorers
- Wicket statistics
- Player of the Match awards
- Dismissal analysis

### 4. Toss Analysis
- Toss decision statistics
- Batting-first vs fielding-first analysis
- Toss winner vs match winner comparison

### 5. Venue Analysis
- Matches played at different venues
- City-wise match distribution

### 6. Season Trends
- Season-wise match statistics
- Runs scored across seasons
- Winning margin analysis

### 7. Match Insights
- Match result analysis
- First innings and chasing statistics
- Match-level insights

### 8. Data Explorer
- Explore the available datasets
- View match and ball-by-ball records

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Streamlit | Interactive dashboard |
| Plotly | Data visualization |
| Git and GitHub | Version control |

## Dataset Description

The project uses two IPL datasets:

**1. matches.csv**
- Match information
- Teams
- Season
- Venue
- Toss details
- Match results

**2. deliveries.csv**
- Ball-by-ball information
- Batting team
- Bowling team
- Batsman
- Bowler
- Runs
- Wickets

## Project Structure

```text
IPL-Analytics/
│
├── app.py
├── requirements.txt
├── test_backend.py
│
├── ipl_data/
│   ├── matches.csv
│   └── deliveries.csv
│
└── backend/
    ├── __init__.py
    ├── data_loader.py
    ├── team_analysis.py
    ├── player_analysis.py
    ├── match_analysis.py
    ├── toss_analysis.py
    ├── venue_analysis.py
    └── season_analysis.py
```

## Installation and Setup

### Step 1: Clone the repository

```bash
git clone https://github.com/chandrasekhar-source/IPL-Cricket-Data-analysis.git
```

### Step 2: Navigate to the project folder

```bash
cd IPL-Cricket-Data-analysis
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run the application

```bash
python -m streamlit run app.py
```

The dashboard will open in your browser.

## Testing

Run the backend test file using:

```bash
python test_backend.py
```

## Future Enhancements

- Predictive
