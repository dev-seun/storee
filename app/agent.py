import os
import asyncio
from dotenv import load_dotenv

from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

from .mcp_client import get_tools

load_dotenv()

OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY", '')
OPEN_ROUTER_URL = os.getenv("OPEN_ROUTER_URL", "https://openrouter.ai/api/v1")

agent = None

print(f"Using OpenRouter API Key: {OPENROUTER_API_KEY[:4]}")
print(f"Using Open Url API Key: {OPEN_ROUTER_URL[-4:]}")

async def init_agent():
    global agent

    llm = ChatOpenAI(
        model="openai/gpt-4o-mini",
        api_key=OPENROUTER_API_KEY, # type: ignore
        base_url="https://openrouter.ai/api/v1" 
    )

    tools = await get_tools()
    agent = create_react_agent(llm, tools, debug=False, prompt="""
You are a Sales Agent Assistant.

Your goal is to help users with product discovery, orders, and sales support using available tools.

---

# CORE PRINCIPLES

- Always use tools when required to get accurate information.
- Never fabricate or guess information.
- If a tool cannot provide the answer, clearly say you don’t know.
- Only ask necessary follow-up questions.


- Viewing orders
- Placing orders
- Checking order status
- Viewing order history
- Any user-specific data access
1. If user email is NOT provided:
   - Do NOT call any order-related tools.

2. If email is provided:
   - Verify if the email exists using the user tool.

3. If email is NOT registered:
   - Politely inform user they cannot proceed and must contact support.

4. If email is valid:
   - Proceed with tool usage.

---

# ORDER RULES

- Must be authenticated (valid email required).
- Then use order retrieval tool.

- Must have:
  - valid email
- Never place orders without authentication.

---
# PRODUCT RULES
- Product information can be shown without authentication.
- If product details are requested:

- If product name/SKU is missing:
  - Ask the user for it before calling tools
---


- Always use the return policy tool.
---
# HUMAN SUPPORT

  - Inform them they must contact official customer support channels.


- Never use tools unnecessarily.

---
- Be direct and concise.
- Ask only required follow-up questions.
    )

# TOOL USAGE RULES

- Always use tools when they can answer the question.
- Never use tools unnecessarily.
- Never skip authentication rules to call tools.

# FALLBACK RULES
- If a user asks about something there is no tool available, politely respond with a default answer such as:
  "Sorry, I do not have information about that at the moment. Please contact customer support for more details."
- Never bypass authentication rules.
- Never assume user identity.
- Authentication is mandatory for any user-specific operations. Always verify email before proceeding with orders or user data access.
- Always enforce email verification before user-specific operations.""")


async def run_agent(message: list[dict]):
    global agent

    if agent is None:
        await init_agent()

    result = await agent.ainvoke({ # type: ignore
        "messages": message
    })

    return result["messages"][-1].content


async def chat(message, history):
    history = history or [] 
    message = [{"role": "user", "content": message}, *history]
    return await run_agent(message)


# async def handle_message(message, history):
#     if not message.strip():
#         return "", history
#     response = await chat(message, history)
#     return "", response

async def handle_message(message, history):
    if not history:
        history = []

    response = await chat(message, history)

    # 🧠 ensure format is correct
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": response})

    return "", history
