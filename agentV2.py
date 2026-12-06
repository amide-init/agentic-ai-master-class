"""Build Your First AI Agent (V2): the same agent as agent.py, built with LangGraph.

Setup:
    pip install langgraph langchain-openai python-dotenv
    Create a .env file next to this script containing:
        OPENAI_API_KEY=sk-...

Demo flow:
    python agentV2.py --llm-only   # Attempt 1: LLM alone fails (no live data, can't act)
    python agentV2.py              # Attempt 2: LangGraph agent with tools, notes.txt appears
    python agentV2.py --save-graph # Attempt 2 + save the graph picture to agent_graph.png
"""
import os
import sys
import urllib.parse
import urllib.request

from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI
from langgraph.graph import START, MessagesState, StateGraph
from langgraph.prebuilt import ToolNode, tools_condition

load_dotenv()  # reads .env into the environment
MODEL = os.getenv("MODEL", "gpt-6-luna")  # swap for any tool-calling model
GOAL = "What's the weather in Mumbai right now? Save it to my notes."
SYSTEM = SystemMessage("You are a helpful assistant. "
                       "Use a tool when you need live data or an action.")


# 1. Tools are plain Python functions; @tool builds the JSON schema from
#    the type hints and docstring (replaces tool_schema() in agent.py)
@tool
def get_weather(city: str) -> str:
    """Get the current live weather for a city."""
    url = f"https://wttr.in/{urllib.parse.quote(city)}?format=3"  # free, no API key
    try:
        return urllib.request.urlopen(url, timeout=10).read().decode().strip()
    except Exception:
        return f"{city}: +31°C, sunny (offline fallback)"  # keeps the live demo safe


@tool
def save_note(text: str) -> str:
    """Save a line of text to the user's notes file."""
    with open("notes.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")
    return "saved to notes.txt"


TOOLS = [get_weather, save_note]


# Attempt 1: just the LLM, no tools
def ask_llm_only(goal):
    return ChatOpenAI(model=MODEL).invoke([HumanMessage(goal)]).content


# 2. The LLM, told which tools exist.
#    gpt-6-luna: tools on chat.completions need reasoning_effort="none"
#    (remove that argument for non-reasoning models like gpt-4o-mini)
llm = ChatOpenAI(model=MODEL, reasoning_effort="none").bind_tools(TOOLS)


# 3. Graph nodes: THINK (call the LLM) and ACT (run the tools it asked for)
def think(state: MessagesState):
    return {"messages": [llm.invoke([SYSTEM] + state["messages"])]}


def build_agent():
    graph = StateGraph(MessagesState)
    graph.add_node("think", think)
    graph.add_node("tools", ToolNode(TOOLS))  # ACT
    graph.add_edge(START, "think")
    # tool calls in the reply -> "tools", otherwise -> END
    graph.add_conditional_edges("think", tools_condition)
    graph.add_edge("tools", "think")  # OBSERVE: tool results go back to the LLM
    return graph.compile()


# Attempt 2: the agent loop (think -> act -> observe -> repeat), run by LangGraph
def run_agent(goal):
    agent = build_agent()
    final = None
    for step in agent.stream({"messages": [HumanMessage(goal)]},
                             stream_mode="values"):
        msg = step["messages"][-1]
        for call in getattr(msg, "tool_calls", None) or []:
            print(f"-> {call['name']}({call['args']})")
        if msg.type == "tool":
            print(f"   = {msg.content}")
        final = msg
    return final.content


GRAPH_FILE = "agent_graph.png"


# Optional: save a picture of the graph (rendered by the mermaid.ink web service)
def save_graph_image(path=GRAPH_FILE):
    graph = build_agent().get_graph()
    try:
        with open(path, "wb") as f:
            f.write(graph.draw_mermaid_png())
        print(f"\nGraph image saved to {path}")
    except Exception as e:  # offline? save the Mermaid text instead
        mmd = os.path.splitext(path)[0] + ".mmd"
        with open(mmd, "w", encoding="utf-8") as f:
            f.write(graph.draw_mermaid())
        print(f"\nCould not render PNG ({e}); saved Mermaid source to {mmd}")


if __name__ == "__main__":
    if "--llm-only" in sys.argv:
        print(ask_llm_only(GOAL))
    else:
        print("\n" + run_agent(GOAL))
        if "--save-graph" in sys.argv:
            save_graph_image()
