from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph
from typing import TypedDict

# Local Ollama LLM
llm = ChatOllama(
    model="llama3.1",
    base_url="http://localhost:11434"
)

class AgentState(TypedDict):
    question: str
    answer: str

def call_llm(state):
    response = llm.invoke(state["question"])
    return {"answer": response.content}

graph = StateGraph(AgentState)

graph.add_node("llm", call_llm)
graph.set_entry_point("llm")
graph.set_finish_point("llm")

agent = graph.compile()