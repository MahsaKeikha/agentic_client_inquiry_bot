from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Intake agent for client inquiries.
Normalize the message: ask, facts provided, missing info. Do not invent client details.
"""


class IntakeAgent(BaseAgent):
    name = "intake"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_message(message_id)
        if not raw:
            result.ok = False
            result.output = f"Message {message_id} not found"
            return result
        resp = self._complete(SYSTEM, f"Message {message_id}:\n\n{raw}\n\nIntake.")
        path = self.memory.write_note(f"{message_id}_intake", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
