import asyncio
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

            # ১. ফাইলের তথ্য
            r = await session.call_tool("describe_workbook", {"path": PATH})
            print("== describe_workbook ==")
            print(r.content[0].text)

            # ২. আগের data পড়া
            r = await session.call_tool("read_range",
                {"path": PATH, "sheet": "Marks", "range": "A1:C3"})
            print("== read_range ==")
            print(r.content[0].text)

            # ৩. নতুন row লেখা
            r = await session.call_tool("write_range", {
                "path": PATH, "sheet": "Marks", "at": "A4",
                "rows": [["Salma", 75, 85]],
            })
            print("== write_range ==")
            print(r.content[0].text)

            # ৪. আবার পড়ে দেখা
            r = await session.call_tool("read_range",
                {"path": PATH, "sheet": "Marks", "range": "A1:C4"})
            print("== আবার পড়ছি ==")
            print(r.content[0].text)

asyncio.run(main())
