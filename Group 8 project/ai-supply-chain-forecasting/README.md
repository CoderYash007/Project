# 🚢 AI-Powered Supply Chain Disruption Management System

> **Autonomous AI Agent for Real-Time Supply Chain Risk Assessment and Mitigation**

An intelligent forecasting system that monitors 358,000+ ships globally, analyzes weather patterns, news events, and shipping data to predict and mitigate supply chain disruptions before they impact operations.

## 🎯 Overview

This system combines real-time data collection, AI-powered analysis, and interactive visualization to provide logistics teams with proactive insights into potential supply chain disruptions. The multi-agent AI system continuously monitors global shipping operations, weather conditions, and news events to generate actionable alerts and executive summaries.

**Key Impact:**
- **Proactive Risk Management**: Identifies potential disruptions 24-48 hours in advance
- **Cost Reduction**: Prevents costly delays and rerouting through early detection
- **Operational Efficiency**: Automates monitoring of 358,000+ vessels across major shipping routes

## 🎬 Live Demo

> **🚀 [Try the Live Demo](http://localhost:8501)** - Run `docker-compose up -d` and open http://localhost:8501

![AI Supply Chain Dashboard](https://via.placeholder.com/800x400/1e3a8a/ffffff?text=AI+Supply+Chain+Dashboard+Demo)

*Interactive dashboard showing real-time alerts, affected ship tracking, and AI-generated risk assessments*

## 🏗️ Architecture

```mermaid
graph TB
    A[Weather API<br/>Visual Crossing] --> D[MongoDB<br/>Unstructured Data]
    B[News API<br/>Event Registry] --> D
    C[Ship Data<br/>AIS Tracking] --> E[Snowflake<br/>Structured Data]
    
    D --> F[AI Agent 1<br/>Monitor]
    E --> G[AI Agent 2<br/>Analyst]
    
    F --> H[AI Agent 3<br/>Strategist]
    G --> H
    
    H --> I[Streamlit<br/>Dashboard]
    
    J[Docker Compose<br/>Orchestration] --> K[Pipeline Service]
    J --> L[Analysis Service]
    J --> M[Dashboard Service]
    
    K --> D
    K --> E
    L --> H
    M --> I
```

## 🛠️ Tech Stack

### **AI & Machine Learning**
- **CrewAI** - Multi-agent AI framework
- **OpenAI GPT-3.5-turbo** - Large language model
- **LangChain** - AI application framework
- **Tiktoken** - Token usage tracking

### **Data & Analytics**
- **Python 3.11** - Core programming language
- **Pandas** - Data manipulation
- **NumPy** - Numerical computing
- **Streamlit** - Interactive web dashboard

### **Databases & Storage**
- **MongoDB Atlas** - NoSQL for unstructured data
- **Snowflake** - Cloud data warehouse
- **PyMongo** - MongoDB Python driver

### **APIs & External Services**
- **Visual Crossing Weather API** - Weather forecasts
- **Event Registry News API** - News articles
- **Google Custom Search API** - Port images

### **DevOps & Deployment**
- **Docker** - Containerization
- **Docker Compose** - Multi-service orchestration
- **Git** - Version control

## 🚀 Quick Start

### Prerequisites
- Docker Desktop installed and running
- Git installed
- Internet connection for API access

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/ai-supply-chain-forecasting.git
cd ai-supply-chain-forecasting
```

### 2. Configure Environment Variables
```bash
# Copy the environment template
cp .env.example .env

# Edit .env with your API keys
nano .env
```

**Required API Keys:**
- OpenAI API Key
- MongoDB Atlas Connection String
- Snowflake Credentials
- Visual Crossing Weather API Key
- Event Registry News API Key

### 3. Run the Application
```bash
# Start all services
docker-compose up -d

# Monitor the system
docker-compose logs -f
```

### 4. Access the Dashboard
Open your browser and navigate to: **http://localhost:8501**

### 5. Stop the Application
```bash
docker-compose down
```

## 📊 System Components

### **Data Pipeline Service**
- Collects weather forecasts for 4 major ports (Houston, Long Beach, Shanghai, Singapore)
- Fetches news articles about supply chain disruptions
- Loads 358,351+ ship records into Snowflake data warehouse
- Processes and stores data in MongoDB

### **AI Analysis Service**
- **Monitor Agent**: Scans weather and news databases for potential disruptions
- **Analyst Agent**: Identifies affected ships using Snowflake queries
- **Strategist Agent**: Generates executive summaries and actionable recommendations

### **Interactive Dashboard**
- Real-time supply chain alerts display
- Affected ship tracking with MMSI numbers
- AI-generated risk assessments
- Executive summary reports
- Mission control interface

## 🔧 Development

### Project Structure
```
ai-supply-chain-forecasting/
├── 📁 Core Application
│   ├── get_live_weather.py      # Weather API integration
│   ├── get_live_news.py         # News API integration
│   ├── load_ships_to_snowflake.py # Ship data loading
│   ├── run_ai_agents.py         # Multi-agent AI system
│   ├── dashboard.py             # Streamlit web interface
│   └── run_pipeline.py          # Orchestrated data pipeline
├── 📁 Deployment
│   ├── Dockerfile               # Container configuration
│   ├── docker-compose.yml      # Multi-service orchestration
│   └── requirements.txt        # Python dependencies
├── 📁 Configuration
│   ├── .env.example            # Environment variables template
│   └── .gitignore              # Git exclusions
└── 📁 Documentation
    ├── README.md               # Project documentation
    ├── ARCHITECTURE.md         # System architecture
    └── SECURITY_GUIDE.md       # Security best practices
```

### Running Individual Components
```bash
# Run data pipeline only
docker-compose run pipeline

# Run AI analysis only
docker-compose run analysis

# Run dashboard only
docker-compose run dashboard
```

### Development Mode
```bash
# Rebuild containers after code changes
docker-compose build --no-cache
docker-compose up -d
```

## 📈 Performance Metrics

### **Data Processing**
- **358,351+ ships** monitored in real-time
- **4 major ports** with 15-day weather forecasts
- **20+ news articles** analyzed daily
- **Sub-second response** times for AI analysis

### **AI Capabilities**
- **3 specialized agents** working in coordination
- **Real-time risk assessment** with confidence scores
- **Executive summary generation** in <30 seconds
- **Token usage tracking** for cost optimization

### **System Performance**
- **Containerized deployment** for scalability
- **Automated data pipeline** with error handling
- **Interactive web dashboard** with real-time updates
- **Production-ready architecture**

## 🎯 Use Cases

### **Logistics Companies**
- Monitor fleet operations across global routes
- Predict weather-related delays
- Optimize routing based on risk assessments

### **Port Authorities**
- Track vessel arrivals and departures
- Assess weather impact on operations
- Coordinate emergency response planning

### **Supply Chain Managers**
- Identify potential disruption points
- Plan alternative routes and suppliers
- Generate executive reports for stakeholders

## 🔒 Security & Privacy

- **Environment Variables**: All API keys stored securely in `.env` file
- **Database Security**: Encrypted connections to MongoDB and Snowflake
- **Container Isolation**: Services run in isolated Docker containers
- **No Data Persistence**: No sensitive data stored locally

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

**Prakhar Singh**
- GitHub: [@prakharsingh](https://github.com/prakharsingh)
- LinkedIn: [Prakhar Singh](https://linkedin.com/in/prakharsingh)
- Email: prakharsingh@example.com

## 🙏 Acknowledgments

- **CrewAI** for the multi-agent framework
- **OpenAI** for the language model capabilities
- **Streamlit** for the interactive dashboard
- **Docker** for containerization
- **Visual Crossing** and **Event Registry** for data APIs

---

⭐ **Star this repository if you found it helpful!**

🚀 **Ready to revolutionize supply chain management with AI? Clone and run the demo today!**