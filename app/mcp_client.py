from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient({
    "orders": {
        "url": "https://mpc-server-pq34.onrender.com/sse",
        "transport": "sse",
    }
#    "shop": {
#         "command": "uv",
#         "args": ["run", "main.py"],
#         "cwd": "/Users/apple/Documents/CleanUp/Github/LLM_ENG/final_projecet/server/weather",
#         "transport": "stdio",
#     }
})


async def get_tools():
    return await client.get_tools()