"""
Cricket Analytics Module
Statistical analysis and insights for cricket data
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
import seaborn as sns
import os

class CricketAnalytics:
    def __init__(self, players_df, matches_df, teams_df):
        self.players_df = players_df
        self.matches_df = matches_df
        self.teams_df = teams_df
    
    def get_top_performers(self, metric='runs_scored', top_n=10):
        """Get top performers based on specified metric"""
        if metric in self.players_df.columns:
            return self.players_df.nlargest(top_n, metric)[['player_name', 'team', metric]]
        return pd.DataFrame()
    
    def get_team_performance_summary(self):
        """Calculate comprehensive team performance metrics"""
        team_stats = []
        
        for _, team in self.teams_df.iterrows():
            team_code = team['team_code']
            
            # Get team players
            team_players = self.players_df[self.players_df['team'] == team_code]
            
            # Calculate team metrics
            total_runs = team_players['runs_scored'].sum()
            total_wickets = team_players['wickets_taken'].sum()
            avg_strike_rate = team_players['strike_rate'].mean()
            avg_economy = team_players[team_players['economy_rate'] > 0]['economy_rate'].mean()
            
            team_stats.append({
                'team': team_code,
                'team_name': team['team_name'],
                'total_runs': total_runs,
                'total_wickets': total_wickets,
                'avg_strike_rate': round(avg_strike_rate, 2),
                'avg_economy': round(avg_economy, 2) if not pd.isna(avg_economy) else 0,
                'wins': team['wins'],
                'losses': team['losses'],
                'win_percentage': round((team['wins'] / team['matches_played']) * 100, 1)
            })
        
        return pd.DataFrame(team_stats)
    
    def analyze_batting_performance(self):
        """Analyze batting performance across teams"""
        batting_stats = self.players_df[self.players_df['runs_scored'] > 0].copy()
        
        analysis = {
            'top_run_scorers': batting_stats.nlargest(10, 'runs_scored')[['player_name', 'team', 'runs_scored', 'average']],
            'highest_strike_rates': batting_stats.nlargest(10, 'strike_rate')[['player_name', 'team', 'strike_rate', 'runs_scored']],
            'most_centuries': batting_stats.nlargest(10, 'centuries')[['player_name', 'team', 'centuries', 'runs_scored']],
            'most_fifties': batting_stats.nlargest(10, 'fifties')[['player_name', 'team', 'fifties', 'runs_scored']],
            'team_batting_avg': batting_stats.groupby('team').agg({
                'runs_scored': 'sum',
                'average': 'mean',
                'strike_rate': 'mean'
            }).round(2)
        }
        
        return analysis
    
    def analyze_bowling_performance(self):
        """Analyze bowling performance across teams"""
        bowling_stats = self.players_df[self.players_df['wickets_taken'] > 0].copy()
        
        analysis = {
            'top_wicket_takers': bowling_stats.nlargest(10, 'wickets_taken')[['player_name', 'team', 'wickets_taken', 'bowling_average']],
            'best_bowling_average': bowling_stats.nsmallest(10, 'bowling_average')[['player_name', 'team', 'bowling_average', 'wickets_taken']],
            'best_economy_rate': bowling_stats.nsmallest(10, 'economy_rate')[['player_name', 'team', 'economy_rate', 'wickets_taken']],
            'team_bowling_avg': bowling_stats.groupby('team').agg({
                'wickets_taken': 'sum',
                'bowling_average': 'mean',
                'economy_rate': 'mean'
            }).round(2)
        }
        
        return analysis
    
    def get_player_comparison(self, player1_name, player2_name):
        """Compare two players across all metrics"""
        player1 = self.players_df[self.players_df['player_name'] == player1_name]
        player2 = self.players_df[self.players_df['player_name'] == player2_name]
        
        if player1.empty or player2.empty:
            return None
        
        comparison_metrics = [
            'runs_scored', 'average', 'strike_rate', 'centuries', 'fifties',
            'wickets_taken', 'bowling_average', 'economy_rate', 'catches'
        ]
        
        comparison = pd.DataFrame({
            'Metric': comparison_metrics,
            player1_name: [player1.iloc[0][metric] for metric in comparison_metrics],
            player2_name: [player2.iloc[0][metric] for metric in comparison_metrics]
        })
        
        return comparison
    
    def analyze_match_trends(self):
        """Analyze match trends and patterns"""
        matches_df = self.matches_df.copy()
        matches_df['date'] = pd.to_datetime(matches_df['date'])
        
        analysis = {
            'matches_per_venue': matches_df['venue'].value_counts(),
            'toss_impact': matches_df.groupby('toss_decision')['winner'].apply(
                lambda x: (x == matches_df.loc[x.index, 'toss_winner']).mean()
            ),
            'win_margins': matches_df.groupby('win_type')['win_margin'].describe(),
            'team_head_to_head': self._calculate_head_to_head()
        }
        
        return analysis
    
    def _calculate_head_to_head(self):
        """Calculate head-to-head records between teams"""
        h2h_matrix = pd.DataFrame(0, index=self.teams_df['team_code'], columns=self.teams_df['team_code'])
        
        for _, match in self.matches_df.iterrows():
            winner = match['winner']
            loser = match['team1'] if match['team2'] == winner else match['team2']
            h2h_matrix.loc[winner, loser] += 1
        
        return h2h_matrix
    
    def get_fantasy_insights(self):
        """Generate fantasy cricket insights"""
        players_df = self.players_df.copy()
        
        # Calculate fantasy points (simplified scoring)
        players_df['fantasy_points'] = (
            players_df['runs_scored'] * 1 +
            players_df['wickets_taken'] * 25 +
            players_df['catches'] * 8 +
            players_df['centuries'] * 16 +
            players_df['fifties'] * 8
        )
        
        insights = {
            'top_fantasy_players': players_df.nlargest(15, 'fantasy_points')[
                ['player_name', 'team', 'role', 'fantasy_points', 'runs_scored', 'wickets_taken']
            ],
            'best_value_players': players_df[players_df['matches_played'] >= 10].copy(),
            'role_wise_top_performers': {}
        }
        
        # Role-wise analysis
        for role in players_df['role'].unique():
            role_players = players_df[players_df['role'] == role]
            insights['role_wise_top_performers'][role] = role_players.nlargest(5, 'fantasy_points')[
                ['player_name', 'team', 'fantasy_points']
            ]
        
        return insights
    
    def generate_insights_summary(self):
        """Generate key insights and findings"""
        insights = []
        
        # Top performer insights
        top_run_scorer = self.players_df.loc[self.players_df['runs_scored'].idxmax()]
        insights.append(f"🏏 Top Run Scorer: {top_run_scorer['player_name']} ({top_run_scorer['team']}) with {top_run_scorer['runs_scored']} runs")
        
        top_wicket_taker = self.players_df.loc[self.players_df['wickets_taken'].idxmax()]
        insights.append(f"🎯 Top Wicket Taker: {top_wicket_taker['player_name']} ({top_wicket_taker['team']}) with {top_wicket_taker['wickets_taken']} wickets")
        
        # Team insights
        top_team = self.teams_df.loc[self.teams_df['wins'].idxmax()]
        insights.append(f"🏆 Most Successful Team: {top_team['team_name']} with {top_team['wins']} wins")
        
        # Performance insights
        high_sr_players = self.players_df[self.players_df['strike_rate'] > 150]
        insights.append(f"⚡ {len(high_sr_players)} players have strike rate above 150")
        
        # Economy insights
        economical_bowlers = self.players_df[
            (self.players_df['economy_rate'] < 7) & (self.players_df['wickets_taken'] > 10)
        ]
        insights.append(f"🎳 {len(economical_bowlers)} bowlers have economy rate below 7 with 10+ wickets")
        
        return insights

def load_cricket_data():
    """Load cricket data from CSV files"""
    try:
        # Try different paths for data files
        data_paths = [
            'data/',
            '../data/',
            os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'data/')
        ]
        
        players_df = None
        matches_df = None
        teams_df = None
        
        for data_path in data_paths:
            try:
                players_df = pd.read_csv(os.path.join(data_path, 'players_stats.csv'))
                matches_df = pd.read_csv(os.path.join(data_path, 'matches_data.csv'))
                teams_df = pd.read_csv(os.path.join(data_path, 'teams_info.csv'))
                break
            except FileNotFoundError:
                continue
        
        if players_df is None:
            raise FileNotFoundError("Could not find data files in any expected location")
            
        return players_df, matches_df, teams_df
    except FileNotFoundError as e:
        print(f"Error loading data: {e}")
        return None, None, None

if __name__ == "__main__":
    # Test analytics module
    players_df, matches_df, teams_df = load_cricket_data()
    
    if players_df is not None:
        analytics = CricketAnalytics(players_df, matches_df, teams_df)
        
        print("=== Cricket Analytics Test ===")
        
        # Test top performers
        top_batsmen = analytics.get_top_performers('runs_scored', 5)
        print(f"\nTop 5 Run Scorers:")
        print(top_batsmen)
        
        # Test insights
        insights = analytics.generate_insights_summary()
        print(f"\nKey Insights:")
        for insight in insights:
            print(insight)
        
        print("\nAnalytics module test completed!")
    else:
        print("Failed to load cricket data for testing.")