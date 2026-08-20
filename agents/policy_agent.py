from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Policy agent for client replies.
Check for over promising, privacy issues, and forbidden commitments.
"""


class PolicyAgent(BaseAgent):
    name = "policy"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Message {message_id}\n\n## Draft\n{self.memory.read_draft(f'{message_id}_reply')}\n\nPolicy check."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{message_id}_policy", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
