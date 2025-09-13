# 🌍 Wonderplanner - AI Trip Planner

An intelligent AI-powered travel planning application that generates personalized itineraries, accommodation recommendations, and trip deals using a microservices architecture with liquid glass UI design.

## ✨ Features

- **AI-Powered Planning**: Intelligent trip planning with personalized recommendations
- **Multi-Agent Architecture**: Specialized agents for flights, accommodations, and activities
- **Liquid Glass UI**: Modern, responsive design with glassmorphism effects
- **Browser Integration**: Direct links to booking platforms (Google Flights, Expedia, Booking.com, etc.)
- **Real-time Recommendations**: Dynamic suggestions based on your preferences and budget

## 🏗️ Architecture

### Microservices Design
The application uses a **unified server architecture** that combines multiple specialized AI agents:

- **Host Agent**: Orchestrates the entire planning process
- **Flight Agent**: Handles flight search and recommendations
- **Stay Agent**: Manages accommodation suggestions
- **Activities Agent**: Provides activity and attraction recommendations

### A2A (Agent-to-Agent) Communication
The system uses a custom **A2A (Agent-to-Agent) communication framework**:

- **`a2a_client.py`**: Handles HTTP communication between agents
- **`a2a_server.py`**: Creates FastAPI applications for agent endpoints
- **Unified Architecture**: All agents run within a single FastAPI server for simplified deployment

### Google ADK Integration
The project integrates with **Google ADK (Application Development Kit)** for:
- Enhanced search capabilities
- Location-based services
- Travel data enrichment
- API integrations with Google services

## 📁 Project Structure

```
Traveller/
├── agents/                          # AI Agent implementations
│   ├── activities_agent/
│   │   ├── activities_agent.py      # Activities recommendation logic
│   │   └── task_manager.py          # Task management for activities
│   ├── flight_agent/
│   │   ├── flight_agent.py          # Flight search and recommendations
│   │   └── task_manager.py          # Task management for flights
│   ├── host_agent/
│   │   ├── host_agent.py            # Main orchestration logic
│   │   └── task_manager.py          # Host agent task management
│   └── stay_agent/
│       ├── stay_agent.py            # Accommodation recommendations
│       └── task_manager.py          # Task management for stays
├── common/                          # Shared utilities
│   ├── a2a_client.py                # Agent-to-agent communication client
│   └── a2a_server.py                # FastAPI server creation utilities
├── schema/                          # Data schemas and models
│   └── schema.py                    # Pydantic models for data validation
├── app.py                           # Streamlit frontend application
├── unified_server.py                # Main FastAPI server (unified architecture)
├── unified_host_task_manager.py     # Host agent for unified server
├── requirements.txt                 # Python dependencies
├── pyproject.toml                   # Project configuration
└── README.md                        # This file
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip or uv package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone 
   cd Traveller
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   # or using uv
   uv sync
   ```

3. **Set up environment variables**
   ```bash
   # Create a .env file with your API keys
   GOOGLE_API_KEY=your_google_api_key
   # Add other required environment variables
   ```

### Running the Application

#### Option 1: Unified Server (Recommended)
The application uses a unified server architecture for simplified deployment:

```bash
# Start the unified server
python unified_server.py
```

The server will start on `http://localhost:8000`

#### Option 2: Frontend Only
To run just the Streamlit frontend:

```bash
# Start the Streamlit app
streamlit run app.py
```

The frontend will be available at `http://localhost:8501`

### Complete Setup
For the full experience, run both services:

1. **Terminal 1**: Start the backend server
   ```bash
   python unified_server.py
   ```

2. **Terminal 2**: Start the frontend
   ```bash
   streamlit run app.py
   ```

## 🔧 Configuration

### Environment Variables
Create a `.env` file in the project root:

```env
# Google API Configuration
GOOGLE_API_KEY=your_google_api_key_here

# Server Configuration
HOST=0.0.0.0
PORT=8000

# Database Configuration (if applicable)
DATABASE_URL=your_database_url

# Other API Keys
EXPEDIA_API_KEY=your_expedia_key
BOOKING_API_KEY=your_booking_key
```

### API Endpoints

The unified server provides the following endpoints:

- `POST /run` - Main travel planning endpoint
- `POST /flight` - Flight-specific recommendations
- `POST /stay` - Accommodation recommendations
- `POST /activities` - Activity recommendations
- `GET /health` - Health check endpoint

## 🎨 UI Features

### Liquid Glass Design
- **Glassmorphism Effects**: Frosted glass backgrounds with blur effects
- **Responsive Layout**: Optimized for desktop, tablet, and mobile
- **Smooth Animations**: CSS animations for enhanced user experience
- **Modern Typography**: Space Grotesk and Inter fonts for professional appearance

### Browser Integration
Direct integration with popular booking platforms:
- **Flights**: Google Flights, Expedia, Kayak
- **Accommodations**: Booking.com, Airbnb, Google Maps
- **Activities**: TripAdvisor, Viator, GetYourGuide

## 🤖 AI Agents

### Host Agent
- Orchestrates the entire planning process
- Coordinates between flight, stay, and activities agents
- Aggregates recommendations into a cohesive travel plan

### Flight Agent
- Searches for optimal flight options
- Considers budget, dates, and preferences
- Provides multiple booking options

### Stay Agent
- Recommends accommodations based on budget and location
- Considers hotel types, amenities, and reviews
- Integrates with booking platforms

### Activities Agent
- Suggests attractions and activities
- Considers interests, budget, and time constraints
- Provides booking links for experiences

## 🔄 A2A Communication

The Agent-to-Agent (A2A) communication system enables:

- **Asynchronous Communication**: Non-blocking agent interactions
- **Error Handling**: Robust error management between agents
- **Scalability**: Easy addition of new agents
- **Monitoring**: Built-in logging and monitoring capabilities

### A2A Client Usage
```python
from common.a2a_client import call_agent

# Call an agent endpoint
response = await call_agent("http://localhost:8001/run", payload)
```

### A2A Server Setup
```python
from common.a2a_server import create_app
from agents.flight_agent.task_manager import run

app = create_app(agent=run)
```


### Adding New Agents
1. Create agent directory in `agents/`
2. Implement agent logic in `agent_name.py`
3. Create task manager in `task_manager.py`
4. Add endpoint to `unified_server.py`

### Customizing UI
- Modify CSS in `app.py` for styling changes
- Update HTML structure for layout modifications
- Add new browser integration links as needed

## 📊 API Usage

### Request Format
```json
{
  "origin": "New York",
  "destination": "Paris",
  "start_date": "2024-06-01",
  "end_date": "2024-06-10",
  "budget": 2000
}
```

### Response Format
```json
{
  "flights": "Flight recommendations...",
  "stay": "Accommodation suggestions...",
  "activities": "Activity recommendations..."
}
```
