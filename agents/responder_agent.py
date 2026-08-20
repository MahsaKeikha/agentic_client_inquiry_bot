from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Responder agent for client email and chat.
Draft a clear, polite reply using intake, channel style, and KB. No unapproved discounts.
"""


class ResponderAgent(BaseAgent):
    name = "responder"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Message {message_id}\n\n## Channel\n{self.memory.read_note(f'{message_id}_channel')}\n\n"
            f"## Intake\n{self.memory.read_note(f'{message_id}_intake')}\n\n"
            f"## KB\n{self.memory.read_note(f'{message_id}_kb')}\n\nDraft reply."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{message_id}_reply", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
