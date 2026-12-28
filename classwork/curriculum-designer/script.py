from typing import List
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import os

load_dotenv()

# Retrieve the API key
API_KEY = os.getenv("GROQ_API_KEY")

# Retrieve the MODEL name
MODEL_NAME = os.getenv("GROQ_MODEL")


from langchain_core.prompts import (
    ChatPromptTemplate,
    MessagesPlaceholder
)

from langchain_groq import ChatGroq

# Define the JSON Schema

class CurriculumModule(BaseModel):
    module_number: int
    module_name: str
    topics: List[str]
    hands_on_exercise: str
    duration_hours: float


class CurriculumResponse(BaseModel):
    programme_title: str
    target_audience: str
    total_duration_hours: float
    learning_objectives: List[str]
    modules: List[CurriculumModule]


# Define the ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", """
ROLE:
You are an expert curriculum designer

GOAL:
Design an industry-standard technical curriculum
progressing from foundational to advanced concepts

CONTEXT:
The programme is intended for working professionals
upgrading their technical skills for real-world project

CONSTRAINTS:
- Avoid unnecessary theoretical content
- Ensuring logical learning order
- Include hands-on exercises
- Avoid topic repitition
- Avoid unnecessary mathematics
- Strictly ensure the training duaration is met

STYLE:
Professional, consise and industry-oriented

OUTPUT FORMAT:
Return structured JSON format matching supplied schema
Ensure all modules, topics and durations are populated

USER QUERY:
{user_query}
"""),
    MessagesPlaceholder(
        variable_name="user_instructions",
        optional=True
    )
])

# Define the ChatModel (ChatGroq)
llm = ChatGroq(
    model=MODEL_NAME,
    api_key=API_KEY,
    temperature=0.7,
    max_tokens=5000
)

# Enable Structured Output
structured_llm = llm.with_structured_output(CurriculumResponse)

# Create an LLM Chain
chain = prompt | structured_llm

# Invoke the ChatModel

result = chain.invoke({

    "user_query": """
    Design a 40-hour Generative AI programme
    for experienced Python developers.
    """,

    "user_instructions": [
        ("human", "Include LangChain, LangGraph, RAG and Agentic AI."),
        ("human", "Include one end-to-end capstone project.")
    ]

})

# Display the output
print(result.model_dump.json(indent=2))