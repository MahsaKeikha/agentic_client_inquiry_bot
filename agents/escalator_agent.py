from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Escalator agent.
Decide whether a human specialist must take over. Build handoff fields if yes.
"""


class EscalatorAgent(BaseAgent):
    name = "escalator"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Message {message_id}\n\n## Classification\n{self.memory.read_note(f'{message_id}_classification')}\n\n"
            f"## Intake\n{self.memory.read_note(f'{message_id}_intake')}\n\nEscalation assessment."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{message_id}_escalation", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
