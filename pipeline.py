import threading
from agents import AICompanionAgent, EntitiesExtractionAgent
from prompts import COMPANION_PROMPT_TEMPLATE
from tools import entities_extraction_tools


class RunPipeline:
    def __init__(self):
        self.companion_agent = AICompanionAgent(
            COMPANION_PROMPT_TEMPLATE, verbose=False
        )

        self.user_profile_updater = EntitiesExtractionAgent(
            tools=entities_extraction_tools
        )

    def process(self, user_input: str) -> str:
        """Memproses satu kali pesan user."""

        profile_thread = threading.Thread(
            target=self.user_profile_updater.update_user_profile,
            args=(user_input,)
        )
        profile_thread.start()

        # Jalankan companion agent langsung
        response = self.companion_agent.talk(user_input)
        return response

    def run(self, user_input: str):
        """API utama pipeline (1 input → 1 output)."""
        ai_reply = self.process(user_input)
        return ai_reply
