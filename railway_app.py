"""Railway web entry point for the RCX dashboard."""
import os
from aiohttp import web

from main import create_web_app

app = create_web_app()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8080"))
    web.run_app(
        app,
        host="0.0.0.0",
        port=port,
        access_log=None,
        shutdown_timeout=30,
    )
