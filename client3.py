import asyncio, json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

params = StdioServerParameters(
    command="uvx",
    args=["excel-mcp-server", "stdio", "--allow-dir", "/content/workbooks"],
)
PATH = "/content/workbooks/test.xlsx"

async def main():
    async with stdio_client(params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # ১. create_chart এর schema দেখা
            tools = await session.list_tools()
            for t in tools.tools:
                if t.name == "create_chart":
                    print("== schema ==")
                    print(json.dumps(t.inputSchema, indent=1, ensure_ascii=False))

            # ২. chart বানানোর চেষ্টা (আন্দাজ করা argument)
            r = await session.call_tool("create_chart", {
                "path": PATH,
                "sheet": "Marks",
                "chart_type": "column",
                "source": "A1:B4",
                "at": "E2",
                "name": "MathChart",
            })
            print("== create_chart ==")
            print(r.content[0].text)

asyncio.run(main())
