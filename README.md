# Airi Token Creator Dashboard API

A comprehensive Python client library and documentation for interacting with the Airi Token Creator Dashboard API. This repository provides tools to access creator statistics, recipient analysis, market data, and more.

## Table of Contents
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Features](#features)
- [API Documentation](#api-documentation)
- [Examples](#examples)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Usage Guide](#usage-guide)
- [Contributing](#contributing)
- [License](#license)

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager
- Access to Airi Dashboard API server

### Setup

1. Clone the repository:
```bash
git clone https://github.com/AiriOnBags/airi-api-sdk.git
cd airi-api-sdk
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

3. Configure the API endpoint (default is https://api.airionbags.xyz):
```python
from api_client.airi_api_client import AiriAPIClient
# Use default API endpoint
client = AiriAPIClient()
# Or specify custom endpoint
client = AiriAPIClient("https://api.airionbags.xyz")
```

## Quick Start

```python
from api_client.airi_api_client import AiriAPIClient

# Initialize client with default API endpoint
client = AiriAPIClient()  # Uses https://api.airionbags.xyz

# Get dashboard statistics
stats = client.get_stats()
print(f"Total Creators: {stats.get('total_creators')}")
print(f"Total Recipients: {stats.get('total_recipients')}")

# Search for creators
creators = client.search_creators("finnbags", limit=5)
for creator in creators:
    print(f"{creator.get('twitter_username')} - {creator.get('type')}")

# Analyze recipient performance
analysis = client.analyze_recipient_performance('finnbags', period='7d')
print(f"Total Fees: {analysis.get('total_fees_sol')} SOL")
print(f"Bonding Share: {analysis.get('bonding_share_percent')}%")
```

## Features

### Core Functionality
- **Creator Management**: Search, list, and get detailed information about creators
- **Recipient Analysis**: Analyze recipient performance, fees, and bonding shares
- **Market Data**: Access real-time and historical market data
- **Statistics Dashboard**: Get comprehensive platform statistics
- **Data Export**: Export analysis results to CSV format
- **Trend Analysis**: Analyze trends across different time periods

### API Endpoints Covered
- Dashboard statistics
- Creator listings with pagination and filtering
- Detailed creator/recipient information
- Chart data for visualizations
- Recipient performance analysis
- CSV export functionality

## API Documentation

Detailed API documentation is available in [docs/API_DOCUMENTATION.md](docs/API_DOCUMENTATION.md)

### Available Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/stats` | GET | Dashboard statistics |
| `/api/creators` | GET | List creators/recipients |
| `/api/creator/{wallet}` | GET | Creator details |
| `/api/chart-data` | GET | Chart visualization data |
| `/api/recipients/list` | GET | Recipients list |
| `/api/analyze/recipients` | GET | Recipient analysis |
| `/api/analyze/export` | GET | Export analysis to CSV |

## Examples

### Basic Usage
```python
# See examples/basic_usage.py for complete example
python examples/basic_usage.py
```

### Data Analysis
```python
# See examples/data_analysis.py for advanced analysis
python examples/data_analysis.py
```

### Key Example Scenarios

#### 1. Get Top Recipients
```python
recipients = client.get_top_recipients(limit=10)
for recipient in recipients:
    print(f"{recipient.get('twitter_username')}: {recipient.get('fees_as_recipient_sol')} SOL")
```

#### 2. Compare Multiple Recipients
```python
recipients = ['finnbags', 'Matt_Furie', 'PRguitarman']
for name in recipients:
    analysis = client.analyze_recipient_performance(name)
    print(f"{name}: Rank #{analysis.get('rank')}, Fees: {analysis.get('total_fees_sol')} SOL")
```

#### 3. Export Analysis Report
```python
# Export recipient analysis to CSV
client.export_recipient_analysis('analysis_report.csv')
```

#### 4. Get Market Trends
```python
# Get market data for different periods
for period in ['24h', '7d', '30d']:
    data = client.get_chart_data(period=period)
    print(f"{period}: {len(data.get('data', []))} data points")
```

## Project Structure

```
airi-api-sdk/
├── README.md                 # This file
├── requirements.txt          # Python dependencies
├── api_client/
│   └── airi_api_client.py   # Main API client library
├── docs/
│   └── API_DOCUMENTATION.md # Detailed API documentation
├── examples/
│   ├── basic_usage.py       # Basic usage examples
│   └── data_analysis.py     # Advanced analysis examples
└── tests/
    └── test_api_client.py   # Unit tests (optional)
```

## Requirements

Create a `requirements.txt` file with:
```
requests>=2.28.0
pandas>=1.5.0
python-dateutil>=2.8.0
```

## Usage Guide

### Initialize the Client
```python
from api_client.airi_api_client import AiriAPIClient

# Default connection to official API
client = AiriAPIClient()  # Uses https://api.airionbags.xyz

# Custom server address (if self-hosting)
client = AiriAPIClient("http://your-server:port")
```

### Common Operations

#### Dashboard Overview
```python
stats = client.get_stats()
market_data = client.get_market_overview(period='24h')
```

#### Creator Operations
```python
# List all creators
creators = client.get_creators(page=1, per_page=50, filter='all')

# Search for specific creator
results = client.search_creators("username", limit=10)

# Get creator details
details = client.get_creator_details("wallet_address")
```

#### Recipient Analysis
```python
# List recipients
recipients = client.get_recipients_list(page=1, per_page=50)

# Analyze specific recipient
analysis = client.analyze_recipient_performance('recipient_name', period='7d')

# Compare multiple recipients
data = client.get_recipient_analysis(['name1', 'name2'], period='30d')
```

#### Data Export
```python
# Export to CSV
client.export_recipient_analysis('output.csv')
```

### Error Handling
```python
try:
    data = client.get_stats()
    if data and data.get('success'):
        # Process data
        print(data)
    else:
        print("API request failed")
except Exception as e:
    print(f"Error: {e}")
```

### Best Practices
1. Always check for `success` field in responses
2. Handle network errors gracefully
3. Use appropriate pagination for large datasets
4. Cache responses when appropriate to reduce API calls
5. Use batch operations when analyzing multiple entities

## Configuration

### Environment Variables (Optional)
```bash
export AIRI_API_URL="https://api.airionbags.xyz"
export AIRI_API_TIMEOUT=30
```

### Custom Configuration
```python
client = AiriAPIClient(
    base_url="https://api.airionbags.xyz",
    timeout=30,
    retry_count=3
)
```

## Testing

Run the examples to test the connection:
```bash
# Test basic functionality
python examples/basic_usage.py

# Test data analysis features
python examples/data_analysis.py
```

## Troubleshooting

### Common Issues

1. **Connection Refused**
   - Ensure the API server is running
   - Check the server address and port
   - Verify network connectivity

2. **Empty Responses**
   - Check if data exists for the requested period
   - Verify parameter formats

3. **Import Errors**
   - Ensure all dependencies are installed
   - Check Python version compatibility

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## Support

For issues or questions:
- Check the [API Documentation](docs/API_DOCUMENTATION.md)
- Review example scripts
- Open an issue on GitHub

## License

This project is licensed under the MIT License.

## Acknowledgments

Built for the Airi Token Creator Dashboard platform.

---

## API Base URL

The official API is available at: **https://api.airionbags.xyz**

All endpoints are publicly accessible without authentication.