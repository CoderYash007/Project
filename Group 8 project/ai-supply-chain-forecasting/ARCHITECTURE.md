# 🏗️ System Architecture

## High-Level Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Weather API   │    │    News API     │    │   Ship Data     │
│ Visual Crossing │    │ Event Registry  │    │   AIS Tracking  │
└─────────┬───────┘    └─────────┬───────┘    └─────────┬───────┘
          │                      │                      │
          ▼                      ▼                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Data Collection Layer                       │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐           │
│  │   Weather   │  │    News     │  │    Ships    │           │
│  │  Pipeline   │  │  Pipeline   │  │  Pipeline   │           │
│  └─────────────┘  └─────────────┘  └─────────────┘           │
└─────────────────────────────────────────────────────────────────┘
          │                      │                      │
          ▼                      ▼                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Data Storage Layer                        │
│  ┌─────────────────┐              ┌─────────────────┐          │
│  │    MongoDB      │              │    Snowflake    │          │
│  │ Unstructured    │              │   Structured    │          │
│  │ Weather & News  │              │   Ship Data    │          │
│  └─────────────────┘              └─────────────────┘          │
└─────────────────────────────────────────────────────────────────┘
          │                      │
          ▼                      ▼
┌─────────────────────────────────────────────────────────────────┐
│                      AI Analysis Layer                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐           │
│  │   Monitor   │  │   Analyst   │  │  Strategist │           │
│  │    Agent    │  │    Agent    │  │    Agent    │           │
│  └─────────────┘  └─────────────┘  └─────────────┘           │
└─────────────────────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Presentation Layer                          │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │              Streamlit Dashboard                        │   │
│  │  • Real-time Alerts                                    │   │
│  │  • Affected Ship Tracking                              │   │
│  │  • AI Risk Assessments                                │   │
│  │  • Executive Summaries                                │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

## Docker Services Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    Docker Compose Orchestration                │
└─────────────────────────────────────────────────────────────────┘
          │
          ▼
┌─────────────────────────────────────────────────────────────────┐
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐           │
│  │  Pipeline   │  │  Analysis   │  │  Dashboard  │           │
│  │   Service   │  │   Service   │  │   Service   │           │
│  │             │  │             │  │             │           │
│  │ • Weather   │  │ • Monitor   │  │ • Streamlit │           │
│  │ • News      │  │ • Analyst   │  │ • Web UI   │           │
│  │ • Ships     │  │ • Strategist│  │ • Port 8501│           │
│  └─────────────┘  └─────────────┘  └─────────────┘           │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

1. **Data Collection**: APIs → Pipeline Service → Databases
2. **AI Processing**: Databases → Analysis Service → AI Agents
3. **Visualization**: AI Results → Dashboard Service → Web Interface

## Technology Stack

### Frontend
- **Streamlit**: Interactive web dashboard
- **HTML/CSS**: UI styling and layout

### Backend
- **Python 3.11**: Core application logic
- **CrewAI**: Multi-agent AI framework
- **OpenAI GPT-3.5**: Language model

### Data Layer
- **MongoDB**: Unstructured data (weather, news)
- **Snowflake**: Structured data (ship tracking)
- **PyMongo**: MongoDB integration
- **Snowflake Connector**: Data warehouse integration

### Infrastructure
- **Docker**: Containerization
- **Docker Compose**: Service orchestration
- **Environment Variables**: Configuration management

### External APIs
- **Visual Crossing**: Weather data
- **Event Registry**: News articles
- **Google Custom Search**: Port images (optional)
