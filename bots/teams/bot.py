from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ChannelAccount


class TeamsJuriBot(ActivityHandler):
    async def on_message_activity(self, turn_context: TurnContext):
        user_text = turn_context.activity.text or ""
        await turn_context.send_activity(f"Juri received: {user_text}. Connect backend API for HR response.")

    async def on_members_added_activity(
        self, members_added: [ChannelAccount], turn_context: TurnContext
    ):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity("Hello! I am Juri, your Human First HR Copilot.")
