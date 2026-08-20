from agents.base import BaseAgent, AgentResult

SYSTEM = """You are the Classifier agent.
Assign intent, priority, and sentiment for routing.
"""


class ClassifierAgent(BaseAgent):
    name = "classifier"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = f"Message {message_id}\n\n## Intake\n{self.memory.read_note(f'{message_id}_intake')}\n\nClassify."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{message_id}_classification", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
