from agno.agent import Agent
from agno.models.groq import Groq
from agno.db.sqlite import SqliteDb
from dotenv import load_dotenv
from rich.pretty import pprint

load_dotenv()
db=SqliteDb(db_file="agno.db")
db.clear_memories()
def build_agent():
    return Agent(
        db=db,
        model=Groq(id="llama-3.3-70b-versatile"),
       # tools=[DuckDuckGoTools()],
        markdown=True,
        #instructions="You are a helpful travel expert.",
       # add_datetime_to_context=True,
       add_history_to_context=True,
       enable_user_memories=True
    )

groq_agent = build_agent()
user_id="rahul@gmail.com"
groq_agent.print_response("i am a rahul and i am working as data scientist in google",user_id=user_id)
groq_agent.print_response("who am i?",user_id=user_id)
memories=groq_agent.get_user_memories(
    user_id=user_id
)
print("MEMORIES: ")
pprint(memories)