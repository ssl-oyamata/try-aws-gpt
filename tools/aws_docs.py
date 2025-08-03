# tools/aws_docs.py
from loguru import logger
from typing import List
from awslabs.aws_documentation_mcp_server.server_aws import search_documentation
from mcp.server.fastmcp import Context
from agents import function_tool

# awslabs モジュールのログ出力を無効化（DEBUG含む）
logger.disable("awslabs.aws_documentation_mcp_server")


class SimpleContext(Context):
    # async def log(self, msg: str): pass
    async def error(self, msg: str): print(f"[ERROR] {msg}")


@function_tool(
    description_override="Search AWS documentation using official AWS Docs API. Returns list of summaries and URLs")
async def search_aws_docs(query: str, limit: int = 5) -> List[str]:
    # print(f"🔍 search_aws_docs called with query: {query}")
    ctx = SimpleContext()
    results = await search_documentation(ctx=ctx, search_phrase=query, limit=limit)
    return [
        f"{r.title}\n{r.url}\n{r.context or ''}".strip()
        for r in results
    ]
