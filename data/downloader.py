import aiohttp
import aiofiles
import time
import os
from aiolimiter import AsyncLimiter

async def download_html(url, settings):
    async with settings["rate"]:
        connector = aiohttp.TCPConnector(limit=settings["max_tcp_connections"])
        async with aiohttp.ClientSession(connector=connector) as session:
            async with session.get(url, headers=settings["headers"]) as response:
                html = await response.text()

                file_path = os.path.join(settings["cache_dir"], settings["output_path"])
                async with aiofiles.open(file_path, "w", encoding="utf-8") as f:
                    await f.write(html)

                return html