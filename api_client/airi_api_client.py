#!/usr/bin/env python3
"""
Airi API Client
A Python client for interacting with the Airi Token Creator Dashboard API
"""

import requests
import json
from typing import Dict, List, Optional, Any
from datetime import datetime
import time

class AiriAPIClient:
    """Client for interacting with Airi Dashboard API endpoints"""
    
    def __init__(self, base_url: str = "https://api.airionbags.xyz"):
        """
        Initialize the API client
        
        Args:
            base_url: Base URL of the Airi API server
        """
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def _make_request(self, method: str, endpoint: str, params: Dict = None, data: Dict = None) -> Dict:
        """
        Make HTTP request to API
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path
            params: URL parameters
            data: Request body data
            
        Returns:
            Response JSON data
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = self.session.request(
                method=method,
                url=url,
                params=params,
                json=data
            )
            response.raise_for_status()
            
            # Handle CSV responses
            if 'text/csv' in response.headers.get('Content-Type', ''):
                return {'data': response.text, 'type': 'csv'}
            
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            return None
    
    # ========== Creator Endpoints ==========
    
    def get_creators(self, page: int = 1, per_page: int = 20, 
                    filter: str = 'all', search: str = '') -> Dict:
        """
        Get list of creators/recipients
        
        Args:
            page: Page number for pagination
            per_page: Number of items per page
            filter: Filter type ('all', 'creators', 'recipients')
            search: Search query string
            
        Returns:
            Dict with creators data and pagination info
        """
        params = {
            'page': page,
            'per_page': per_page,
            'filter': filter
        }
        if search:
            params['search'] = search
            
        return self._make_request('GET', '/api/creators', params=params)
    
    def get_creator_details(self, wallet_address: str, view: str = 'all') -> Dict:
        """
        Get detailed information about a specific creator/recipient
        
        Args:
            wallet_address: Wallet address of the creator
            view: View type ('all', 'creator', 'recipient')
            
        Returns:
            Detailed creator information including tokens and activity
        """
        params = {'view': view}
        return self._make_request('GET', f'/api/creator/{wallet_address}', params=params)
    
    # ========== Stats Endpoints ==========
    
    def get_stats(self) -> Dict:
        """
        Get dashboard statistics
        
        Returns:
            Dashboard statistics including creators, recipients, tokens, etc.
        """
        return self._make_request('GET', '/api/stats')
    
    def get_chart_data(self, period: str = '24h', chart_type: str = 'market') -> Dict:
        """
        Get chart data for visualizations
        
        Args:
            period: Time period ('24h', '7d', '30d')
            chart_type: Type of chart data ('market', 'volume', 'activity')
            
        Returns:
            Chart data points for the specified period
        """
        params = {
            'period': period,
            'type': chart_type
        }
        return self._make_request('GET', '/api/chart-data', params=params)
    
    # ========== Recipient Analysis Endpoints ==========
    
    def get_recipients_list(self, page: int = 1, per_page: int = 50, 
                           search: str = '') -> Dict:
        """
        Get list of recipients for analysis
        
        Args:
            page: Page number
            per_page: Items per page
            search: Search query
            
        Returns:
            List of recipients with basic stats
        """
        params = {
            'page': page,
            'per_page': per_page
        }
        if search:
            params['search'] = search
            
        return self._make_request('GET', '/api/recipients/list', params=params)
    
    def get_recipient_analysis(self, recipients: List[str], period: str = '7d') -> Dict:
        """
        Get detailed analysis for specific recipients
        
        Args:
            recipients: List of recipient names
            period: Analysis period ('24h', '7d', '30d')
            
        Returns:
            Detailed recipient analysis including bonding share, fees, etc.
        """
        params = {
            'recipients': ','.join(recipients),
            'period': period
        }
        return self._make_request('GET', '/api/analyze/recipients', params=params)
    
    def export_recipient_analysis(self, output_file: str = None) -> bool:
        """
        Export recipient analysis to CSV
        
        Args:
            output_file: Path to save CSV file (optional)
            
        Returns:
            True if export successful, False otherwise
        """
        response = self._make_request('GET', '/api/analyze/export')
        
        if response and response.get('type') == 'csv':
            if output_file:
                with open(output_file, 'w') as f:
                    f.write(response['data'])
                print(f"Analysis exported to {output_file}")
            else:
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                filename = f"recipient_analysis_{timestamp}.csv"
                with open(filename, 'w') as f:
                    f.write(response['data'])
                print(f"Analysis exported to {filename}")
            return True
        return False
    
    # ========== Utility Methods ==========
    
    def search_creators(self, query: str, limit: int = 10) -> List[Dict]:
        """
        Search for creators by name or wallet
        
        Args:
            query: Search query
            limit: Maximum number of results
            
        Returns:
            List of matching creators
        """
        data = self.get_creators(per_page=limit, search=query)
        if data and data.get('success'):
            return data.get('data', [])
        return []
    
    def get_top_recipients(self, limit: int = 10) -> List[Dict]:
        """
        Get top recipients by fees earned
        
        Args:
            limit: Number of top recipients to return
            
        Returns:
            List of top recipients
        """
        data = self.get_recipients_list(per_page=limit)
        if data and data.get('success'):
            return data.get('recipients', [])
        return []
    
    def analyze_recipient_performance(self, recipient_name: str, period: str = '7d') -> Dict:
        """
        Get comprehensive performance analysis for a recipient
        
        Args:
            recipient_name: Name of the recipient
            period: Analysis period
            
        Returns:
            Performance metrics and analysis
        """
        data = self.get_recipient_analysis([recipient_name], period)
        
        if data and data.get('success'):
            recipients = data.get('recipients', [])
            if recipients:
                recipient = recipients[0]
                
                # Calculate additional metrics
                analysis = {
                    'name': recipient.get('recipient_name'),
                    'rank': recipient.get('rank'),
                    'total_fees_sol': recipient.get('total_fees'),
                    'total_uses': recipient.get('total_uses'),
                    'bonding_share_percent': recipient.get('success_rate'),
                    'highest_single_fee': recipient.get('highest_fee'),
                    'highest_fee_token': recipient.get('highest_token'),
                    'wallet_address': recipient.get('recipient'),
                    'hourly_activity': data.get('hourly', [])
                }
                
                # Calculate average fee per use
                if analysis['total_uses'] > 0:
                    analysis['avg_fee_per_use'] = analysis['total_fees_sol'] / analysis['total_uses']
                else:
                    analysis['avg_fee_per_use'] = 0
                
                return analysis
        
        return {}
    
    def get_market_overview(self, period: str = '24h') -> Dict:
        """
        Get market overview statistics
        
        Args:
            period: Time period for analysis
            
        Returns:
            Market overview with key metrics
        """
        stats = self.get_stats()
        chart_data = self.get_chart_data(period=period)
        
        if stats and chart_data:
            return {
                'total_creators': stats.get('total_creators', 0),
                'total_recipients': stats.get('total_recipients', 0),
                'total_graduated': stats.get('total_graduated', 0),
                'period': period,
                'chart_data': chart_data.get('data', [])
            }
        
        return {}


# Example usage
if __name__ == "__main__":
    # Initialize client
    client = AiriAPIClient("http://localhost:3017")
    
    # Get dashboard stats
    print("Dashboard Stats:")
    stats = client.get_stats()
    if stats:
        print(f"  Total Creators: {stats.get('total_creators')}")
        print(f"  Total Recipients: {stats.get('total_recipients')}")
        print(f"  Graduated Tokens: {stats.get('total_graduated')}")
    
    # Get top recipients
    print("\nTop Recipients:")
    recipients = client.get_top_recipients(5)
    for i, r in enumerate(recipients, 1):
        print(f"  {i}. {r.get('twitter_username')} - {r.get('fees_as_recipient_sol'):.2f} SOL")
    
    # Analyze specific recipient
    print("\nAnalyzing finnbags:")
    analysis = client.analyze_recipient_performance('finnbags', '7d')
    if analysis:
        print(f"  Rank: #{analysis.get('rank')}")
        print(f"  Total Fees: {analysis.get('total_fees_sol'):.2f} SOL")
        print(f"  Bonding Share: {analysis.get('bonding_share_percent'):.2f}%")