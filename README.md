# FS API Explorer

An interactive browser-based tool for exploring and testing Freshservice REST API endpoints — no code required.

![FS API Explorer](https://raw.githubusercontent.com/mzendejas8/FS_API_Explorer/main/screenshot.png)

## Features

- **20+ endpoints** across Tickets, Approvals, Agents, Groups, Service Requests, and Assets
- **Smart response rendering** — lists display as tables, single objects display as key-value cards
- **3 response tabs** — formatted UI view, raw JSON, and request payload
- **Endpoint search** — filter by name, method, or description in real time
- **Persistent credentials** — domain and API key saved to localStorage
- **Color-coded HTTP methods** — GET, POST, PUT, DELETE each styled distinctly
- **Status badges** — color-coded 2xx, 4xx, 5xx response codes
- **Copy to clipboard** — grab the raw JSON response instantly

## Setup

**Requirements:** Python 3.8+

```bash
git clone https://github.com/mzendejas8/FS_API_Explorer.git
cd FS_API_Explorer

python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

pip install -r requirements.txt
python app.py
```

The app opens at `http://localhost:5050/index.html`.

## Usage

1. Enter your Freshservice domain (e.g. `yourcompany.freshservice.com`) and API key in the top bar
2. Click **Save**
3. Select an endpoint from the sidebar
4. Fill in any required parameters
5. Click **Send Request**

> Your API key is never stored on a server — it lives in your browser's localStorage and is sent directly to Freshservice.

## Tech Stack

- **Backend:** Python (stdlib `http.server` + `requests`)
- **Frontend:** Vanilla HTML, CSS, JavaScript
- **Fonts:** Orbitron, Share Tech Mono, Rajdhani (Google Fonts)

## Project Structure

```
FS_API_Explorer/
├── app.py            # Local HTTP server + API proxy
├── index.html        # UI (all styles and scripts inline)
├── endpoints.json    # Endpoint definitions
└── requirements.txt
```
