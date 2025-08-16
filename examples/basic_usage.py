#!/usr/bin/env python3
"""
Basic usage examples for Airi API Client
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from api_client.airi_api_client import AiriAPIClient
import json

def main():
    # Initialize the client
    # Default URL is https://api.airionbags.xyz
    client = AiriAPIClient()
    
    print("=" * 50)
    print("AIRI API Client - Basic Usage Examples")
    print("=" * 50)
    
    # Example 1: Get Dashboard Statistics
    print("\n1. Dashboard Statistics")
    print("-" * 30)
    stats = client.get_stats()
    if stats and stats.get('success'):
        print(f"Total Creators: {stats.get('total_creators')}")
        print(f"Active Today: {stats.get('creators_active_today')}")
        print(f"Total Recipients: {stats.get('total_recipients')}")
        print(f"Graduated Tokens: {stats.get('total_graduated')}")
    
    # Example 2: Search for Creators
    print("\n2. Search for Creators")
    print("-" * 30)
    creators = client.search_creators("finn", limit=3)
    for creator in creators:
        print(f"- {creator.get('twitter_username', 'Unknown')} ({creator.get('type')})")
        print(f"  Tokens: {creator.get('token_count')}, MCap: ${creator.get('total_mcap', 0):,.2f}")
    
    # Example 3: Get Top Recipients
    print("\n3. Top Recipients by Fees")
    print("-" * 30)
    recipients = client.get_top_recipients(5)
    for i, recipient in enumerate(recipients, 1):
        name = recipient.get('twitter_username', 'Unknown')
        fees = recipient.get('fees_as_recipient_sol', 0)
        uses = recipient.get('tokens_as_recipient', 0)
        print(f"{i}. {name}")
        print(f"   Fees: {fees:.2f} SOL | Uses: {uses}")
    
    # Example 4: Analyze Specific Recipient
    print("\n4. Recipient Performance Analysis")
    print("-" * 30)
    analysis = client.analyze_recipient_performance('finnbags', '7d')
    if analysis:
        print(f"Recipient: {analysis.get('name')}")
        print(f"Rank: #{analysis.get('rank')}")
        print(f"Total Fees Earned: {analysis.get('total_fees_sol', 0):.2f} SOL")
        print(f"Total Uses: {analysis.get('total_uses', 0)}")
        print(f"Average Fee per Use: {analysis.get('avg_fee_per_use', 0):.4f} SOL")
        print(f"Bonding Share: {analysis.get('bonding_share_percent', 0):.2f}%")
        print(f"Highest Single Fee: {analysis.get('highest_single_fee', 0):.2f} SOL")
        print(f"Highest Fee Token: {analysis.get('highest_fee_token', 'N/A')}")
    
    # Example 5: Get Chart Data
    print("\n5. Market Chart Data (Last 24h)")
    print("-" * 30)
    chart_data = client.get_chart_data(period='24h', chart_type='market')
    if chart_data and chart_data.get('success'):
        data_points = chart_data.get('data', [])
        print(f"Data points: {len(data_points)}")
        if data_points and isinstance(data_points, list) and len(data_points) > 0:
            latest = data_points[-1]
            print(f"Latest market cap: ${latest.get('market_cap', 0):,.2f}")
            print(f"Latest volume: ${latest.get('volume', 0):,.2f}")
    
    # Example 6: Get Creator Details
    print("\n6. Creator Details")
    print("-" * 30)
    # Get first creator from list
    creators_list = client.get_creators(per_page=1)
    if creators_list and creators_list.get('success'):
        creators_data = creators_list.get('data', [])
        if creators_data:
            first_creator = creators_data[0]
            wallet = first_creator.get('wallet_address')
            
            details = client.get_creator_details(wallet)
            if details and details.get('success'):
                info = details.get('data', {}).get('wallet_info', {})
                print(f"Username: {info.get('twitter_username', 'Unknown')}")
                print(f"Wallet: {info.get('wallet_address', '')[:8]}...")
                print(f"Type: {info.get('type', 'Unknown')}")
                
                as_creator = details.get('data', {}).get('as_creator', [])
                as_recipient = details.get('data', {}).get('as_recipient', [])
                print(f"Tokens Created: {len(as_creator)}")
                print(f"Tokens as Recipient: {len(as_recipient)}")

if __name__ == "__main__":
    main()