from langchain_mcp_adapters.client import MultiServerMCPClient

client = MultiServerMCPClient({
    "orders": {
        "url": "https://order-mcp-74afyau24q-uc.a.run.app/mcp",
        "transport": "streamable_http",
    }
})


async def get_tools():
    return await client.get_tools()