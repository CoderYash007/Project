import os
from crewai import Agent, Task, Crew, Process
# CHANGE 1: Import the OpenAI LLM library
from langchain_openai import ChatOpenAI
from pymongo import MongoClient
from langchain.tools import BaseTool
import pandas as pd
from snowflake.connector import connect, Error as SnowflakeError
import tiktoken

# --- Setup: Connect to LLM and Databases ---

# CHANGE 2: Set your OpenAI API Key and use the gpt-3.5-turbo model
# Load from environment variable or .env file
from dotenv import load_dotenv
load_dotenv()
llm = ChatOpenAI(model="gpt-3.5-turbo")

# Connect to MongoDB for unstructured weather and news data
MONGO_CONNECTION_STRING = os.getenv("MONGO_CONNECTION_STRING")
mongo_client = MongoClient(MONGO_CONNECTION_STRING)
db = mongo_client.supply_chain_db
weather_collection = db.raw_weather
news_collection = db.raw_news

# --- Tool Definitions ---

class WeatherDBTool(BaseTool):
    name: str = "Severe Weather Database Tool"
    description: str = "Use this tool to find port cities with a severe weather risk score of 50 or higher."

    def _run(self, *args, **kwargs) -> str:
        query = {"days.severerisk": {"$gte": 50}}
        results = list(weather_collection.find(query, {"location": 1, "days.datetime": 1, "days.severerisk": 1, "_id": 0}))
        return f"Found high-risk weather forecasts: {results}"

class NewsDBTool(BaseTool):
    name: str = "Disruption News Database Tool"
    description: str = "Use this tool to find news articles mentioning supply chain disruptions like 'strike', 'closure', or 'delay'."

    def _run(self, *args, **kwargs) -> str:
        query = {"$or": [{"title": {"$regex": "strike|closure|delay", "$options": "i"}}, {"body": {"$regex": "strike|closure|delay", "$options": "i"}}]}
        results = list(news_collection.find(query, {"title": 1, "url": 1, "_id": 0}))
        return f"Found relevant news articles: {results}"

class SnowflakeQueryTool(BaseTool):
    name: str = "Shipment Impact Analysis Tool"
    description: str = "Use this tool with a SQL query to find which ships (MMSI) are currently moored at or destined for a specific port city (e.g., 'Shanghai')."

    def _run(self, sql_query: str) -> str:
        conn = None  # Initialize conn to None
        try:
                conn = connect(
                    user=os.getenv("SNOWFLAKE_USER"),
                    password=os.getenv("SNOWFLAKE_PASSWORD"),
                    account=os.getenv("SNOWFLAKE_ACCOUNT"),
                warehouse="COMPUTE_WH",
                database="SUPPLY_CHAIN_DB",
                schema="RAW"
            )
            cursor = conn.cursor()
            cursor.execute(sql_query)
            df = pd.DataFrame.from_records(iter(cursor), columns=[x[0] for x in cursor.description])
            return f"Query returned {len(df)} affected ships: {df.to_string()}"
        
        # Catch specific Snowflake errors
        except SnowflakeError as e:
            return f"Snowflake database error: {e}"
        # Catch any other unexpected errors
        except Exception as e:
            return f"An unexpected error occurred: {e}"
        # This 'finally' block ensures the connection is closed, even if an error occurs
        finally:
            if conn:
                conn.close()

# --- Agent Definitions ---

# 1. Monitor Agent: Scans for initial threats
monitor_agent = Agent(
  role='Logistics Intelligence Monitor',
  goal='Scan weather and news databases for any potential supply chain disruptions.',
  backstory='You are a vigilant AI monitoring global data feeds. Your job is to be the first line of defense, detecting potential issues early.',
  verbose=True,
  llm=llm
)

# 2. Impact Analyst Agent: Determines which assets are affected
impact_analyst_agent = Agent(
  role='Shipment Impact Analyst',
  goal='Determine which specific ships are affected by the disruptions identified by the Monitor Agent.',
  backstory='You are a data-driven analyst. When a threat is detected, you use your Snowflake access to query the shipment database and find the exact assets at risk.',
  verbose=True,
  llm=llm
)

# 3. Strategy Agent: Proposes a solution
strategy_agent = Agent(
  role='Supply Chain Solutions Strategist',
  goal='Create a concise, actionable, and data-driven mitigation plan. The plan must be formatted as an executive summary.',
  backstory=(
      "You are a world-class logistics strategist. Your analysis is sharp, and your recommendations are always trusted by executives. "
      "You must analyze the provided threat data, assess the business impact, and produce a clear executive summary. "
      "Your summary must include a risk assessment (Low, Medium, High), a confidence score (0-100%), and a short, pre-formatted communication template to send to port authorities."
  ),
  verbose=True,
  llm=llm
)

# --- Task Definitions ---

task_monitor = Task(
  description='Identify all potential weather and news-related disruptions from the databases. Pass the list of affected cities and news events to the Impact Analyst.',
  expected_output='A bulleted list of high-risk cities from weather forecasts and a list of URLs for relevant news articles.',
  agent=monitor_agent
)

task_analyst = Task(
  description="For each high-risk city identified, write and execute a SQL query using the Shipment Impact Analysis Tool to find all ships that are currently 'Moored' there. Consolidate a list of all affected ship MMSI numbers.",
  expected_output='A final, consolidated list of MMSI numbers for all ships that are directly impacted by the identified disruptions.',
  agent=impact_analyst_agent
)

task_strategist = Task(
  description='Based on the list of affected ships and the nature of the disruptions, create a brief, actionable mitigation plan. The plan should suggest immediate next steps for the logistics team.',
  expected_output='A 2-3 paragraph executive summary outlining the detected risks, the number of ships impacted, and a recommended action plan (e.g., "Immediately contact captains of affected vessels in Shanghai to prepare for potential port delays due to severe weather.").',
  agent=strategy_agent
)

# --- Token Tracking Function ---
def count_tokens(text: str, model: str = "gpt-3.5-turbo") -> int:
    """Estimates the number of tokens a string will use for a given model."""
    encoding = tiktoken.encoding_for_model(model)
    return len(encoding.encode(text))

# --- Assemble and Run the Crew ---

supply_chain_crew = Crew(
  agents=[monitor_agent, impact_analyst_agent, strategy_agent],
  tasks=[task_monitor, task_analyst, task_strategist],
  process=Process.sequential,
  verbose=True
)

print("Kicking off the full AI Supply Chain Monitoring Crew with OpenAI...")
result = supply_chain_crew.kickoff()

# --- Add token usage tracking ---
try:
    token_usage = count_tokens(str(result))
    print(f"\nEstimated token usage for the final report: {token_usage}")
    # You could also log this to a file or database to track costs over time
except Exception as e:
    print(f"\nToken counting error: {e}")
# --------------------------------

print("\n\n########################")
print("## Final Crew Report:")
print("########################\n")
print(result)
