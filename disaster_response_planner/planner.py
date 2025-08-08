import json
from langchain.chat_models import ChatOpenAI
from langchain.prompts import PromptTemplate
from langchain.schema import HumanMessage
from dotenv import load_dotenv
import os

load_dotenv()

def load_reports():
    with open("data/fema_reports.json") as f:
        return json.load(f)

def generate_plan(disaster_type, location):
    reports = load_reports()
    filtered = [r for r in reports if disaster_type.lower() in r["disaster_type"].lower() or location.lower() in r["region"].lower()]
    context = "\n".join([r["summary"] for r in filtered])

    prompt = f"""
You are an AI Disaster Planner. Based on these FEMA reports:

{context}

Create a step-by-step emergency response plan for a {disaster_type} in {location}.
"""

    chat = ChatOpenAI(model="gpt-3.5-turbo", temperature=0.4)
    messages = [HumanMessage(content=prompt)]
    return chat(messages).content
