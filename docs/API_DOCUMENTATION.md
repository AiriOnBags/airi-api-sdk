# Airi API Documentation

## Base URL
```
https://api.airionbags.xyz
```

## Authentication
Currently, the API does not require authentication. All endpoints are publicly accessible.

## Response Format
All API responses follow this general structure:
```json
{
    "success": true,
    "data": {...},
    "message": "Optional message"
}
```

## Endpoints

### 1. Dashboard Statistics
Get overall dashboard statistics including creators, recipients, and token metrics.

**Endpoint:** `GET /api/stats`

**Parameters:**
- `period` (string): Time period - '24h', '7d', '30d' (default: '24h')

**Response:**
```json
{
    "success": true,
    "data": {
        "total_creators": 5891,
        "total_recipients": 8006,
        "total_tokens": 54749,
        "graduated_tokens": 570,
        "total_mcap": 52626470.55,
        "total_volume_24h": 22569.73,
        "creators_active": 480,
        "recipients_active": 307,
        "graduated_active": 9,
        "creators_growth": -46.4,
        "recipients_growth": -52.0,
        "graduated_growth": -55.0,
        "avg_recipient_fee": 93.76,
        "sparkline_data": [...]
    },
    "period": "24h"
}
```

### 2. Creators List
Get paginated list of creators and recipients.

**Endpoint:** `GET /api/creators`

**Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 20, max: 100)
- `filter` (string): Filter type - 'all', 'creators', 'recipients' (default: 'all')
- `search` (string): Search query for username or wallet address

**Example Request:**
```
GET /api/creators?page=1&per_page=20&filter=creators&search=finn
```

**Response:**
```json
{
    "success": true,
    "data": [
        {
            "wallet_address": "BTeqNydtKyDaSxQNRm8ByaUDPK3cpQ1FsXMtaF1Hfaom",
            "username": null,
            "twitter_username": "finnbags",
            "profile_picture_url": "https://pbs.twimg.com/...",
            "is_creator": false,
            "royalty_bps": 10000,
            "token_count": 2600,
            "token_symbols": ["#FINN", "$BAG", "$WIF", ...],
            "displayed_symbols": ["#FINN", "$BAG", "$WIF", ...],
            "remaining_count": 950,
            "total_mcap": 12350982.84,
            "graduated_tokens": 34,
            "graduated_ratio": 1.31,
            "avg_bonding_curve": 62.29,
            "last_activity": "2025-08-16T06:15:36"
        }
    ],
    "pagination": {
        "page": 1,
        "per_page": 20,
        "total": 13897,
        "total_pages": 695
    }
}
```

### 3. Creator Details
Get detailed information about a specific creator or recipient.

**Endpoint:** `GET /api/creator/{wallet_address}`

**Parameters:**
- `view` (string): View type - 'all', 'creator', 'recipient' (default: 'all')

**Example Request:**
```
GET /api/creator/BTeqNydtKyDaSxQNRm8ByaUDPK3cpQ1FsXMtaF1Hfaom?view=all
```

**Response:**
```json
{
    "success": true,
    "data": {
        "wallet_info": {
            "wallet_address": "BTeqNydtKyDaSxQNRm8ByaUDPK3cpQ1FsXMtaF1Hfaom",
            "username": null,
            "twitter_username": "finnbags",
            "profile_picture_url": "https://s3.us-east-1.amazonaws.com/...",
            "has_created": false,
            "created_count": 0,
            "recipient_count": 3976
        },
        "as_creator": [],
        "as_recipient": [
            {
                "creator_wallet": "2b2N2p7xCS9ibDqxwYgXpDSTniJwwye7n93WYuzmr74s",
                "creator_username": "2b2N...r74s",
                "creator_twitter": null,
                "creator_picture": "https://s3.us-east-1.amazonaws.com/...",
                "tokens": [
                    {
                        "token_id": "4s9j11msPcHzKTVQWhpbBDT4eXqbRwWPosxc8wyPBAGS",
                        "symbol": "WIF",
                        "name": "Dildo Wif Hat",
                        "mcap": 4868.13,
                        "volume_24h": 0,
                        "is_graduated": false,
                        "icon": "https://thumbnails.padre.gg/...",
                        "royalty_bps": 10000,
                        "first_pool_created_at": "2025-08-14T00:09:36"
                    }
                ]
            }
        ]
    }
}
```

### 4. Chart Data
Get time-series data for charts and visualizations.

**Endpoint:** `GET /api/chart-data`

**Parameters:**
- `period` (string): Time period - '24h', '7d', '30d' (default: '24h')

**Example Request:**
```
GET /api/chart-data?period=24h
```

**Response:**
```json
{
    "success": true,
    "data": {
        "labels": ["18:00", "19:00", "20:00", ...],
        "mcap": [52438295.78, 52438367.14, ...],
        "volume": [1041.09, 928.89, ...],
        "graduated": [0, 0, 2, 0, 0, 0, 1, 3, ...]
    }
}
```

### 5. Recipients List
Get list of recipients for analysis features.

**Endpoint:** `GET /api/recipients/list`

**Parameters:**
- `page` (int): Page number (default: 1)
- `per_page` (int): Items per page (default: 50)
- `search` (string): Search query

**Example Request:**
```
GET /api/recipients/list?page=1&per_page=10&search=finn
```

**Response:**
```json
{
    "success": true,
    "recipients": [
        {
            "name": "finnbags",
            "wallet": "BTeqNydtKyDaSxQNRm8ByaUDPK3cpQ1FsXMtaF1Hfaom",
            "rank": 1,
            "fees": 22295.26,
            "uses": 4454
        }
    ],
    "pagination": {
        "page": 1,
        "per_page": 10,
        "total": 8006,
        "total_pages": 801
    }
}
```

### 6. Recipient Analysis
Get detailed analysis for specific recipients.

**Endpoint:** `GET /api/analyze/recipients`

**Parameters:**
- `recipients` (string): Comma-separated list of recipient names
- `period` (string): Analysis period - '24h', '7d', '30d' (default: '7d')

**Example Request:**
```
GET /api/analyze/recipients?recipients=finnbags,Matt_Furie&period=7d
```

**Response:**
```json
{
    "success": true,
    "recipients": [
        {
            "recipient_name": "finnbags",
            "recipient": "BTeqNydtKyDaSxQNRm8ByaUDPK3cpQ1FsXMtaF1Hfaom",
            "total_uses": 2054,
            "total_fees": 13697.61,
            "success_rate": 1.23,
            "highest_fee": 2506.78,
            "highest_token": "BTH",
            "rank": 1,
            "peak_hour": 14
        }
    ],
    "hourly": [
        {
            "hour": "2025-08-15T14:00:00Z",
            "hour_of_day": 14,
            "day_of_week": 4,
            "recipient_name": "finnbags",
            "count": 25,
            "graduated_count": 5
        }
    ]
}
```

### 7. Export Recipient Analysis
Export recipient analysis data as CSV.

**Endpoint:** `GET /api/analyze/export`

**Response:**
- Content-Type: `text/csv`
- Downloads a CSV file with recipient analysis data

**Example Request:**
```
GET /api/analyze/export
```

The CSV file includes columns:
- Rank
- Recipient Name
- Wallet Address
- Total Uses
- Total Fees (SOL)
- Average Fee per Token (SOL)
- Bonding Share (%)
- Highest Single Fee (SOL)
- Highest Fee Token

## Error Responses

All endpoints may return error responses in the following format:

```json
{
    "success": false,
    "error": "Error message describing what went wrong"
}
```

Common HTTP status codes:
- `200 OK`: Request successful
- `400 Bad Request`: Invalid parameters
- `404 Not Found`: Resource not found
- `500 Internal Server Error`: Server error

## Rate Limiting
Currently, there are no rate limits implemented. However, please be considerate with request frequency to avoid overloading the server.

## Pagination
For endpoints that support pagination:
- Use `page` parameter to navigate through pages
- Use `per_page` to control items per page (usually max 100)
- Response includes pagination metadata with total items and pages

## Search Functionality
Endpoints with search support:
- Search is case-insensitive
- Searches in both username and wallet address fields
- Partial matches are supported

## Time Periods
Standard time periods used across the API:
- `24h`: Last 24 hours
- `7d`: Last 7 days
- `30d`: Last 30 days

## Data Types
- All monetary values are in SOL unless specified otherwise
- Timestamps are in ISO 8601 format (UTC)
- Percentages are returned as decimal values (e.g., 1.23 for 1.23%)