# Trade Opportunities API

A FastAPI service that analyzes Indian market sectors and returns structured trade opportunity reports using Google Gemini AI and real-time web search.

---

## Tech Stack

- **Framework:** FastAPI (Python)
- **AI Model:** Google Gemini 2.5 Flash
- **Web Search:** DuckDuckGo Search
- **Rate Limiting:** SlowAPI
- **Authentication:** API Key (Header-based)

---


## API USAGE

* **Interactive Swagger UI:** [Open Swagger UI](https://trade-opportunities-api-cv7n.onrender.com/docs)
* **ReDoc documentation:** [Open ReDoc Docs](https://trade-opportunities-api-cv7n.onrender.com/redoc)

### Authentication
All requests require an API key passed as a header:
```
X-API-Key: tradeapi2026
```
---

## Project Structure
```
trade-opportunities-api/
│
├── main.py                 # Entry point
├── requirements.txt        # Dependencies
├── .env                    # Environment variables
├── README.md
│
└── app/
    ├── core/
    │   ├── config.py       # Environment config
    │   ├── auth.py         # API Key authentication
    │   └── rate_limiter.py # Rate limiting setup
    │
    ├── routes/
    │   └── analyze.py      # GET /analyze/{sector}
    │
    ├── services/
    │   ├── search.py       # DuckDuckGo web search
    │   └── gemini.py       # Gemini AI analysis
    │
    └── models/
        └── schemas.py      # Response schemas
```




### Endpoint

#### GET /analyze/{sector}
Returns a detailed markdown trade analysis report for the given sector.

**Supported sectors:**
- pharmaceuticals
- technology
- agriculture
- textiles
- automobile
- chemicals
- electronics
- food
- energy
- steel
- banking
- healthcare

**Example Request:**
```bash
curl -X GET "http://localhost:8000/analyze/pharmaceuticals" \
  -H "X-API-Key: tradeapi2024"
```

**Example Response:**
```markdown
# Pharmaceuticals Sector - India Trade Opportunities Report

## 1. Executive Summary
...

## 2. Current Market Overview
...
```

---

## Rate Limiting
- **5 requests per minute** per IP address
- Exceeding the limit returns HTTP 429

---


## Error Codes

| Code | Meaning |
|------|---------|
| 401  | Invalid or missing API key |
| 400  | Invalid sector name |
| 429  | Rate limit exceeded |
| 500  | Internal server error (AI/Search failure) |

---

## Sample Sectors to Test
```bash
GET /analyze/pharmaceuticals
GET /analyze/technology
GET /analyze/agriculture
GET /analyze/textiles
```