# Modern Dashboard - Universal Display System

A sleek, modern dashboard web application optimized for landscape displays. Built with cutting-edge technologies to deliver real-time information with stunning visuals.

## ✨ Modern Stack

### Frontend
- **React 18** - Modern UI library with hooks and concurrent features
- **TypeScript** - Type-safe development
- **Vite** - Lightning-fast build tool and dev server
- **Tailwind CSS** - Utility-first CSS framework
- **Framer Motion** - Smooth animations and transitions
- **React Query** - Powerful data fetching and caching

### Backend
- **FastAPI** - Modern Python web framework
- **Async/Await** - High-performance async operations
- **Pydantic** - Data validation and settings management
- **aiohttp** - Async HTTP client

### Deployment
- **Docker** - Containerized architecture
- **Nginx** - Production-ready web server
- **Multi-stage builds** - Optimized container images

## 🎨 Features

### Design
- **Glassmorphism UI** - Modern glass-effect cards with blur and transparency
- **Landscape-Optimized Layout** - 3-column grid designed for wide displays
- **Smooth Animations** - Framer Motion powered transitions
- **Dark Theme** - Eye-friendly dark interface with cyan accents
- **Responsive** - Adapts from mobile to ultra-wide displays

### Data Sources
- **Weather** - Real-time weather, 5-day forecast, hourly predictions
- **Calendar** - Google Calendar integration with event display
- **RSS News** - Multi-source news aggregation with ticker
- **Traffic** - Travel times and traffic conditions (Mapbox)

### Technical Features
- **Real-time Updates** - Auto-refresh every 15 minutes
- **Caching** - Smart caching reduces API calls
- **Error Handling** - Graceful fallbacks to mock data
- **Health Checks** - Docker health monitoring
- **Tailscale Ready** - Secure remote access integration

## 🏗️ Architecture

```
┌─────────────────────────────────────────────────────────┐
│                    Docker Compose                        │
└─────────────────────────────────────────────────────────┘
         │                              │
         ▼                              ▼
┌──────────────────┐          ┌──────────────────┐
│  Backend API     │          │  Frontend SPA    │
│  (FastAPI)       │◄────────►│  (React + Vite)  │
│  Port 8000       │          │  Port 8080       │
└──────────────────┘          └──────────────────┘
         │                              │
         ▼                              ▼
┌──────────────────┐          ┌──────────────────┐
│  External APIs   │          │   Nginx Server   │
│  - Weather       │          │   Static Assets  │
│  - Calendar      │          │   Compression    │
│  - RSS Feeds     │          │   Caching        │
│  - Traffic       │          │                  │
└──────────────────┘          └──────────────────┘
```

## 🚀 Quick Start

### Prerequisites
- Docker and Docker Compose
- API keys (see Configuration section)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd dashboard
   ```

2. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your API keys
   ```

3. **Start the dashboard**
   ```bash
   docker compose up -d
   ```

4. **Access the dashboard**
   - Open your browser to `http://localhost:8080`
   - The dashboard will load with live data

### Development Mode

**Backend Development:**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

**Frontend Development:**
```bash
cd frontend
npm install
npm run dev
# Opens at http://localhost:5173
```

## ⚙️ Configuration

### Environment Variables (.env)

```bash
# Required: Weather Data
OPENWEATHER_API_KEY=your_api_key_here
WEATHER_LOCATION=Winston-Salem,NC,US
WEATHER_UNITS=imperial

# Optional: Google Calendar
GOOGLE_CALENDAR_CLIENT_ID=your_client_id
GOOGLE_CALENDAR_CLIENT_SECRET=your_client_secret

# Optional: Traffic Data
MAPBOX_API_KEY=your_mapbox_key

# Settings
RSS_ITEMS_PER_FEED=5
PORT=8080
```

### API Keys Setup

**OpenWeatherMap (Required):**
1. Sign up at https://openweathermap.org/api
2. Get free API key
3. Add to `.env` file

**Google Calendar (Optional):**
1. Go to https://console.cloud.google.com/
2. Create OAuth 2.0 credentials
3. Add `http://localhost:8081` as redirect URI
4. Download credentials and add to `.env`

**Mapbox (Optional):**
1. Sign up at https://account.mapbox.com/
2. Create access token
3. Add to `.env` file

### Dashboard Configuration (backend/config.json)

```json
{
  "weather": {
    "location": "YourCity,State,Country",
    "units": "imperial",
    "timezone": "America/New_York"
  },
  "rss_feeds": {
    "Source Name": "https://example.com/feed.xml"
  },
  "traffic": {
    "destinations": [
      {"name": "Home", "lat": 36.0826, "lng": -80.2741}
    ]
  },
  "display": {
    "refresh_interval": 900,
    "theme": "dark",
    "orientation": "landscape"
  }
}
```

## 📱 Display Setup

### Desktop/Laptop (Kiosk Mode)

**Chrome/Edge:**
```bash
# Windows
chrome.exe --kiosk --app=http://localhost:8080

# macOS
open -a "Google Chrome" --args --kiosk --app=http://localhost:8080

# Linux
google-chrome --kiosk --app=http://localhost:8080
```

### Tablets & Smartphones
1. Open browser to `http://your-server:8080`
2. Add to home screen for app-like experience
3. Use full-screen mode

### Raspberry Pi (Optional)
```bash
# Install minimal browser
sudo apt install chromium-browser

# Auto-start dashboard
cat > ~/.config/autostart/dashboard.desktop << EOF
[Desktop Entry]
Type=Application
Name=Dashboard
Exec=chromium-browser --kiosk --app=http://your-server:8080
EOF
```

## 🐳 Docker Details

### Services

**backend** - FastAPI Python server
- Image: Custom (Python 3.11 slim)
- Port: 8000
- Health: /health endpoint

**frontend** - React SPA served by Nginx
- Image: Multi-stage (Node 20 + Nginx Alpine)
- Port: 8080
- Health: /health endpoint

### Commands

```bash
# Start services
docker compose up -d

# View logs
docker compose logs -f

# Restart services
docker compose restart

# Stop services
docker compose down

# Rebuild after changes
docker compose up -d --build

# View status
docker compose ps
```

## 🎨 Customization

### Changing Colors
Edit `frontend/tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      accent: {
        cyan: '#64ffda',  // Your color here
      }
    }
  }
}
```

### Adding RSS Feeds
Edit `backend/config.json`:
```json
{
  "rss_feeds": {
    "Your Source": "https://example.com/feed.xml"
  }
}
```

### Layout Modifications
- Main layout: `frontend/src/components/Dashboard.tsx`
- Widgets: `frontend/src/components/widgets/`
- Styles: `frontend/src/index.css`

## 🔧 Troubleshooting

### Dashboard not loading
```bash
# Check service status
docker compose ps

# Check logs
docker compose logs backend
docker compose logs frontend

# Restart services
docker compose restart
```

### API errors
- Verify API keys in `.env` file
- Check API key validity
- Review backend logs: `docker compose logs backend`

### Build failures
```bash
# Clean rebuild
docker compose down
docker compose build --no-cache
docker compose up -d
```

## 📊 API Endpoints

Access the backend API directly:

- `GET /` - API info
- `GET /health` - Health check
- `GET /api/dashboard` - All dashboard data
- `GET /api/weather` - Weather data only
- `GET /api/calendar/events` - Calendar events
- `GET /api/rss/articles` - RSS articles
- `GET /api/traffic/destinations` - Traffic data

API docs available at: `http://localhost:8000/docs`

## 🔐 Security

- All secrets in environment variables
- No hardcoded credentials
- Docker containers run as non-root users
- HTTPS ready (add reverse proxy)
- Tailscale integration for secure remote access

## 🚦 Performance

- Frontend: Optimized React build with code splitting
- Backend: Async operations with caching
- Nginx: Gzip compression and static asset caching
- Docker: Multi-stage builds for minimal image size

## 📝 License

MIT License - see LICENSE file for details

## 🙏 Acknowledgments

- Weather data from OpenWeatherMap
- Icons from Lucide React
- UI framework: Tailwind CSS
- Built with React, FastAPI, and Docker
