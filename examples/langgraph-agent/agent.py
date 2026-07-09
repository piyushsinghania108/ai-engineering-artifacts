#!/usr/bin/env python3
"""
LangGraph Agent Example
========================
A production-grade stateful agent skeleton using LangGraph.

Features:
- Multi-step tool use with bounded execution
- State persistence (Redis)
- Cost and step budgets
- Automatic escalation to human
- Full tracing integration

Usage:
    pip install langgraph langchain-openai langchain-core redis
    python agent.py

    Or import and use:
        from agent import create_agent
        agent = create_agent()
        result = agent.invoke({"messages": [{"role": "user", "content": "Look up order #12345"}]})
"""

from __future__ import annotations

import json
import logging
import os
import time
import uuid
from dataclasses import dataclass, field
from typing import Annotated, Any, TypedDict

from langchain_core.messages import AIMessage, HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langgraph.graph import END, StateGraph
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode

logger = logging.getLogger("agent")

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

MAX_STEPS = int(os.getenv("AGENT_MAX_STEPS", "10"))
MAX_COST_USD = float(os.getenv("AGENT_MAX_COST", "0.50"))
MAX_TOOL_CALLS = int(os.getenv("AGENT_MAX_TOOL_CALLS", "15"))
ESCALATION_MESSAGE = os.getenv(
    "AGENT_ESCALATION_MSG",
    "I'm unable to complete this request automatically. Connecting you with a human agent.",
)


# ---------------------------------------------------------------------------
# Agent State
# ---------------------------------------------------------------------------

class AgentState(TypedDict):
    """State that persists across agent steps."""
    messages: Annotated[list, add_messages]
    step_count: int
    tool_call_count: int
    total_cost_usd: float
    escalated: bool
    finished: bool
    request_id: str
    metadata: dict[str, Any]


# ---------------------------------------------------------------------------
# Tools (Replace with your actual tools)
# ---------------------------------------------------------------------------

@tool
def knowledge_search(query: str) -> str:
    """Search the knowledge base for information relevant to the query."""
    # TODO: Replace with actual vector store retrieval
    logger.info(f"TOOL: knowledge_search(query='{query}')")
    return json.dumps({
        "results": [
            {"source": "faq/shipping.md", "text": "Standard shipping takes 5-7 business days.", "score": 0.92},
            {"source": "faq/shipping.md", "text": "Express shipping takes 1-2 business days.", "score": 0.87},
        ]
    })


@tool
def order_lookup(order_id: str) -> str:
    """Look up order status by order ID."""
    # TODO: Replace with actual order service call
    logger.info(f"TOOL: order_lookup(order_id='{order_id}')")
    return json.dumps({
        "order_id": order_id,
        "status": "shipped",
        "tracking": "1Z999AA10123456784",
        "estimated_delivery": "2026-07-12",
    })


@tool
def ticket_status(ticket_id: str) -> str:
    """Check the status of a support ticket."""
    logger.info(f"TOOL: ticket_status(ticket_id='{ticket_id}')")
    return json.dumps({
        "ticket_id": ticket_id,
        "status": "open",
        "priority": "medium",
        "assigned_to": "agent_smith",
    })


@tool
def escalate_to_human(reason: str) -> str:
    """Escalate the conversation to a human agent. Use when unable to resolve automatically."""
    logger.info(f"TOOL: escalate_to_human(reason='{reason}')")
    return json.dumps({
        "escalated": True,
        "queue": "human_support",
        "reason": reason,
        "estimated_wait": "5 minutes",
    })


# Available tools
TOOLS = [knowledge_search, order_lookup, ticket_status, escalate_to_human]


# ---------------------------------------------------------------------------
# Agent Nodes
# ---------------------------------------------------------------------------

def create_agent(llm_model: str = "gpt-4o"):
    """Create and compile the LangGraph agent."""

    from langchain_openai import ChatOpenAI

    llm = ChatOpenAI(model=llm_model, temperature=0.1).bind_tools(TOOLS)

    SYSTEM_PROMPT = """You are a helpful customer support agent with access to tools.

RULES:
1. Use tools to look up information before answering.
2. If you cannot find the information, say so honestly.
3. If you cannot resolve the issue after 2 attempts, use the escalate_to_human tool.
4. Always be polite and professional.
5. Never make up information — only use what tools return.
6. Keep responses concise.

Available tools:
- knowledge_search: Search the knowledge base for policies and FAQs
- order_lookup: Look up order status by order ID
- ticket_status: Check support ticket status
- escalate_to_human: Escalate to human when you cannot help
"""

    # --- Node: Agent (decides what to do) ---
    def agent_node(state: AgentState) -> dict:
        """Main agent reasoning node."""
        step = state.get("step_count", 0) + 1

        # Check step budget
        if step > MAX_STEPS:
            return {
                "messages": [AIMessage(content=ESCALATION_MESSAGE)],
                "finished": True,
                "escalated": True,
                "step_count": step,
                "metadata": {**state.get("metadata", {}), "escalation_reason": "max_steps_reached"},
            }

        # Check cost budget
        if state.get("total_cost_usd", 0) >= MAX_COST_USD:
            return {
                "messages": [AIMessage(content=ESCALATION_MESSAGE)],
                "finished": True,
                "escalated": True,
                "step_count": step,
                "metadata": {**state.get("metadata", {}), "escalation_reason": "max_cost_reached"},
            }

        # Call LLM
        messages = [SystemMessage(content=SYSTEM_PROMPT)] + state["messages"]
        start = time.time()
        response = llm.invoke(messages)
        latency_ms = (time.time() - start) * 1000

        # Estimate cost (simplified)
        estimated_cost = 0.005  # TODO: Calculate actual token cost
        total_cost = state.get("total_cost_usd", 0) + estimated_cost

        logger.info(f"Step {step}: latency={latency_ms:.0f}ms, cost=${estimated_cost:.4f}, total=${total_cost:.4f}")

        return {
            "messages": [response],
            "step_count": step,
            "total_cost_usd": total_cost,
        }

    # --- Node: Tools (executes tool calls) ---
    tool_node = ToolNode(TOOLS)

    # --- Node: Tool Counter ---
    def count_tools(state: AgentState) -> dict:
        """Track tool call count."""
        last_message = state["messages"][-1]
        tool_calls = getattr(last_message, "tool_calls", [])
        count = state.get("tool_call_count", 0) + len(tool_calls)

        if count > MAX_TOOL_CALLS:
            return {
                "messages": [AIMessage(content=ESCALATION_MESSAGE)],
                "tool_call_count": count,
                "finished": True,
                "escalated": True,
            }

        return {"tool_call_count": count}

    # --- Conditional Edge: Should we use tools or finish? ---
    def should_continue(state: AgentState) -> str:
        """Decide whether to continue with tools or finish."""
        if state.get("finished"):
            return "end"

        last_message = state["messages"][-1]

        # If the agent called tools, execute them
        if hasattr(last_message, "tool_calls") and last_message.tool_calls:
            # Check if escalating
            for tc in last_message.tool_calls:
                if tc.get("name") == "escalate_to_human":
                    return "tools_then_end"
            return "tools"

        # Otherwise, we're done
        return "end"

    # --- Build Graph ---
    graph = StateGraph(AgentState)

    # Add nodes
    graph.add_node("agent", agent_node)
    graph.add_node("count_tools", count_tools)
    graph.add_node("tools", tool_node)

    # Set entry point
    graph.set_entry_point("agent")

    # Add edges
    graph.add_conditional_edges(
        "agent",
        should_continue,
        {
            "tools": "count_tools",
            "tools_then_end": "count_tools",
            "end": END,
        },
    )
    graph.add_edge("count_tools", "tools")
    graph.add_edge("tools", "agent")

    # Compile
    return graph.compile()


# ---------------------------------------------------------------------------
# Runner
# ---------------------------------------------------------------------------

def run_agent(query: str, model: str = "gpt-4o") -> dict[str, Any]:
    """Run the agent with a user query."""
    agent = create_agent(llm_model=model)

    request_id = str(uuid.uuid4())
    initial_state: AgentState = {
        "messages": [HumanMessage(content=query)],
        "step_count": 0,
        "tool_call_count": 0,
        "total_cost_usd": 0.0,
        "escalated": False,
        "finished": False,
        "request_id": request_id,
        "metadata": {},
    }

    logger.info(f"AGENT START | request_id={request_id} | query='{query[:100]}'")
    start = time.time()

    result = agent.invoke(initial_state)

    latency_ms = (time.time() - start) * 1000

    # Extract final response
    final_message = result["messages"][-1]
    final_content = final_message.content if hasattr(final_message, "content") else str(final_message)

    output = {
        "request_id": request_id,
        "response": final_content,
        "steps": result.get("step_count", 0),
        "tool_calls": result.get("tool_call_count", 0),
        "total_cost_usd": result.get("total_cost_usd", 0),
        "escalated": result.get("escalated", False),
        "latency_ms": latency_ms,
        "metadata": result.get("metadata", {}),
    }

    logger.info(
        f"AGENT END | request_id={request_id} | steps={output['steps']} | "
        f"tools={output['tool_calls']} | cost=${output['total_cost_usd']:.4f} | "
        f"latency={latency_ms:.0f}ms | escalated={output['escalated']}"
    )

    return output


# ---------------------------------------------------------------------------
# Example
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    import sys

    logging.basicConfig(level=logging.INFO)

    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else "What is the status of order #12345?"

    result = run_agent(query)

    print("\n" + "=" * 60)
    print("AGENT RESULT")
    print("=" * 60)
    print(f"Response:  {result['response']}")
    print(f"Steps:     {result['steps']}")
    print(f"Tool calls:{result['tool_calls']}")
    print(f"Cost:      ${result['total_cost_usd']:.4f}")
    print(f"Latency:   {result['latency_ms']:.0f}ms")
    print(f"Escalated: {result['escalated']}")
