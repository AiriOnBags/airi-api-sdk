#!/usr/bin/env python3
"""
Data analysis and visualization examples using Airi API
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client.airi_api_client import AiriAPIClient
import pandas as pd
import json
from datetime import datetime, timedelta

def analyze_recipient_trends(client, recipient_name, period='7d'):
    """Analyze trends for a specific recipient"""
    
    print(f"\nAnalyzing trends for {recipient_name} (Period: {period})")
    print("-" * 50)
    
    # Get recipient analysis
    data = client.get_recipient_analysis([recipient_name], period)
    
    if not data or not data.get('success'):
        print("Failed to get recipient data")
        return
    
    # Extract hourly data
    hourly_data = data.get('hourly', [])
    
    if not hourly_data:
        print("No hourly data available")
        return
    
    # Convert to DataFrame for analysis
    df = pd.DataFrame(hourly_data)
    
    # Parse dates
    df['timestamp'] = pd.to_datetime(df['hour'])
    df = df.sort_values('timestamp')
    
    # Calculate statistics
    total_uses = df['count'].sum()
    total_graduated = df['graduated_count'].sum()
    graduation_rate = (total_graduated / total_uses * 100) if total_uses > 0 else 0
    
    print(f"Total Uses: {total_uses}")
    print(f"Graduated Tokens: {total_graduated}")
    print(f"Graduation Rate: {graduation_rate:.1f}%")
    
    # Find peak activity times
    df['hour_of_day'] = df['timestamp'].dt.hour
    hourly_activity = df.groupby('hour_of_day')['count'].sum()
    
    if not hourly_activity.empty:
        peak_hour = hourly_activity.idxmax()
        print(f"Peak Activity Hour: {peak_hour}:00")
    
    # Day of week analysis
    df['day_name'] = df['timestamp'].dt.day_name()
    daily_activity = df.groupby('day_name')['count'].sum()
    
    if not daily_activity.empty:
        peak_day = daily_activity.idxmax()
        print(f"Most Active Day: {peak_day}")
    
    return df

def compare_recipients(client, recipient_names):
    """Compare multiple recipients"""
    
    print(f"\nComparing Recipients: {', '.join(recipient_names)}")
    print("-" * 50)
    
    comparison_data = []
    
    for name in recipient_names:
        analysis = client.analyze_recipient_performance(name, '7d')
        if analysis:
            comparison_data.append({
                'Name': name,
                'Rank': analysis.get('rank', 'N/A'),
                'Total Fees (SOL)': analysis.get('total_fees_sol', 0),
                'Total Uses': analysis.get('total_uses', 0),
                'Avg Fee (SOL)': analysis.get('avg_fee_per_use', 0),
                'Bonding Share (%)': analysis.get('bonding_share_percent', 0)
            })
    
    if comparison_data:
        df = pd.DataFrame(comparison_data)
        df = df.sort_values('Total Fees (SOL)', ascending=False)
        
        print("\nRecipient Comparison Table:")
        print(df.to_string(index=False))
        
        # Find insights
        print("\nKey Insights:")
        top_earner = df.iloc[0]
        print(f"- Top Earner: {top_earner['Name']} with {top_earner['Total Fees (SOL)']:.2f} SOL")
        
        most_used = df.loc[df['Total Uses'].idxmax()]
        print(f"- Most Used: {most_used['Name']} with {most_used['Total Uses']} uses")
        
        highest_avg = df.loc[df['Avg Fee (SOL)'].idxmax()]
        print(f"- Highest Avg Fee: {highest_avg['Name']} at {highest_avg['Avg Fee (SOL)']:.4f} SOL per use")
        
        return df
    
    return None

def analyze_market_trends(client):
    """Analyze market trends across different time periods"""
    
    print("\nMarket Trends Analysis")
    print("-" * 50)
    
    periods = ['24h', '7d', '30d']
    trends = {}
    
    for period in periods:
        data = client.get_chart_data(period=period)
        if data and data.get('success'):
            chart_points = data.get('data', [])
            
            if chart_points:
                # Calculate metrics
                volumes = [p.get('volume', 0) for p in chart_points]
                market_caps = [p.get('market_cap', 0) for p in chart_points]
                
                trends[period] = {
                    'avg_volume': sum(volumes) / len(volumes) if volumes else 0,
                    'total_volume': sum(volumes),
                    'avg_market_cap': sum(market_caps) / len(market_caps) if market_caps else 0,
                    'peak_market_cap': max(market_caps) if market_caps else 0,
                    'data_points': len(chart_points)
                }
    
    # Display trends
    for period, metrics in trends.items():
        print(f"\n{period} Metrics:")
        print(f"  Average Volume: ${metrics['avg_volume']:,.2f}")
        print(f"  Total Volume: ${metrics['total_volume']:,.2f}")
        print(f"  Average Market Cap: ${metrics['avg_market_cap']:,.2f}")
        print(f"  Peak Market Cap: ${metrics['peak_market_cap']:,.2f}")
    
    return trends

def export_recipient_report(client, output_dir='reports'):
    """Export comprehensive recipient analysis report"""
    
    print("\nExporting Recipient Analysis Report")
    print("-" * 50)
    
    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    
    # Export CSV from API
    csv_file = os.path.join(output_dir, f'recipient_analysis_{timestamp}.csv')
    success = client.export_recipient_analysis(csv_file)
    
    if success:
        print(f"CSV report exported to: {csv_file}")
        
        # Read the CSV and create summary
        df = pd.read_csv(csv_file)
        
        # Create summary report
        summary_file = os.path.join(output_dir, f'recipient_summary_{timestamp}.txt')
        with open(summary_file, 'w') as f:
            f.write("RECIPIENT ANALYSIS SUMMARY REPORT\n")
            f.write("=" * 50 + "\n")
            f.write(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            
            f.write("TOP PERFORMERS\n")
            f.write("-" * 30 + "\n")
            
            # Top 10 by fees
            top_10 = df.nlargest(10, 'Total Fees (SOL)')
            for _, row in top_10.iterrows():
                f.write(f"{row['Rank']}. {row['Recipient Name']}\n")
                f.write(f"   Fees: {row['Total Fees (SOL)']} SOL\n")
                f.write(f"   Uses: {row['Total Uses']}\n")
                f.write(f"   Bonding Share: {row['Bonding Share (%)']}%\n\n")
            
            f.write("\nSTATISTICS\n")
            f.write("-" * 30 + "\n")
            f.write(f"Total Recipients: {len(df)}\n")
            f.write(f"Total Fees Earned: {df['Total Fees (SOL)'].sum():.2f} SOL\n")
            f.write(f"Average Fees per Recipient: {df['Total Fees (SOL)'].mean():.2f} SOL\n")
            f.write(f"Median Fees per Recipient: {df['Total Fees (SOL)'].median():.2f} SOL\n")
            f.write(f"Total Uses: {df['Total Uses'].sum()}\n")
        
        print(f"Summary report created: {summary_file}")
        
        return csv_file, summary_file
    
    return None, None

def main():
    # Initialize client
    client = AiriAPIClient("http://localhost:3017")
    
    print("=" * 50)
    print("AIRI API - Advanced Data Analysis")
    print("=" * 50)
    
    # 1. Analyze specific recipient trends
    df_trends = analyze_recipient_trends(client, 'finnbags', '7d')
    
    # 2. Compare multiple recipients
    recipients_to_compare = ['finnbags', 'Matt_Furie', 'PRguitarman']
    df_comparison = compare_recipients(client, recipients_to_compare)
    
    # 3. Analyze market trends
    market_trends = analyze_market_trends(client)
    
    # 4. Export comprehensive report
    csv_file, summary_file = export_recipient_report(client)
    
    print("\n" + "=" * 50)
    print("Analysis Complete!")
    if csv_file:
        print(f"Reports saved in: reports/")

if __name__ == "__main__":
    main()