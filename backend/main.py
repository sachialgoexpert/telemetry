from fastapi import FastAPI
from backend.agent import agent
from langfuse import Langfuse

app = FastAPI()

langfuse = Langfuse(
    public_key="pk_xxx",
    secret_key="sk_xxx",
    host="http://localhost:3000"
)

@app.get("/ask")
def ask(question: str):

    with langfuse.start_as_current_span(name="agent-run"):

        result = agent.invoke({"question": question})

        return {"answer": result["answer"]}