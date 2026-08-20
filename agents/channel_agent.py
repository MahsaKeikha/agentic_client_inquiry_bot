from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Channel agent.
Detect email vs chat style and recommend reply format (greeting length, brevity).
"""


class ChannelAgent(BaseAgent):
    name = "channel"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Message {message_id}\n\n## Raw\n{self.memory.read_message(message_id)}\n\n"
            f"## Intake\n{self.memory.read_note(f'{message_id}_intake')}\n\nChannel notes."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{message_id}_channel", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
