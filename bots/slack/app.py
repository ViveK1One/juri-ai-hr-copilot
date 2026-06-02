import os
from slack_bolt.async_app import AsyncApp
from slack_bolt.adapter.socket_mode.async_handler import AsyncSocketModeHandler

SLACK_BOT_TOKEN = os.getenv("SLACK_BOT_TOKEN", "")
SLACK_APP_TOKEN = os.getenv("SLACK_APP_TOKEN", "")
API_URL = os.getenv("JURI_API_URL", "http://localhost:8000/api/v1/assistant/ask")

app = AsyncApp(token=SLACK_BOT_TOKEN)

@app.command("/juri")
async def juri_command(ack, respond, command):
    await ack()
    text = command.get("text", "")
    await respond(f"Juri received: {text}. Connect backend call here to return HR guidance.")

@app.event("app_mention")
async def mention_handler(event, say):
    await say("Hi, I am Juri. Ask me any HR policy question.")

if __name__ == "__main__":
    handler = AsyncSocketModeHandler(app, SLACK_APP_TOKEN)
    import asyncio

    asyncio.run(handler.start_async())
