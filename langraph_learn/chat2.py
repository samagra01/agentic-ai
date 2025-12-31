from dotenv import load_dotenv
from typing_extensions import TypedDict
from typing import Optional, Literal
from langgraph.graph import StateGraph, START, END
from openai import OpenAI
from pydantic import BaseModel, Field

load_dotenv()

client = OpenAI()

class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]

class EvaluationResponse(BaseModel):
    is_good: bool = Field(..., description="Whether the content is good or not")

def chatbot(state: State):
    print("ChatBot Node", state)
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            { "role": "user", "content": state.get("user_query") }
        ]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def evalaute_response(state: State) -> Literal["chatbot_gemini", "endnode"]:
   
    print("evalaute_response Node", state)
    
    response = client.chat.completions.parse(
      model="gpt-4o-mini",
      response_format=EvaluationResponse,
      messages=[
            { "role": "system", "content": "Analyse the content and determine if it's good. Return a boolean value indicating whether the content is good."},
            { "role": "user", "content": state.get("llm_output") }
      ]
    )
    
    # Get the parsed structured response
    evaluation = response.choices[0].message.parsed
    is_good = evaluation.is_good
    
    state["is_good"] = is_good
    
    print(f"Out of first llm {is_good}")
    if is_good:
        return "endnode"
    
    return "chatbot_gemini"

def chatbot_gemini(state: State):
    print("chatbot_gemini Node", state)
    response = client.chat.completions.create(
        model="gpt-4.1",
        messages=[
            { "role": "user", "content": state.get("user_query") }
        ]
    )

    state["llm_output"] = response.choices[0].message.content
    return state

def endnode(state: State):
    print("endnode Node", state)
    return state

graph_builder = StateGraph(State)

graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)
graph_builder.add_node("endnode", endnode)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_conditional_edges("chatbot", evalaute_response)

graph_builder.add_edge("chatbot_gemini", "endnode")
graph_builder.add_edge("endnode", END)

graph = graph_builder.compile()

updated_state = graph.invoke(State({"user_query": "Hey, What is 2 + 2?"}))
print(updated_state)