from agents.base import BaseAgent, AgentResult
from tools.kb_tools import search_kb

SYSTEM = """You are the Knowledge agent.
Select relevant FAQ or policy snippets. Do not invent prices or legal terms not in KB.
"""


class KnowledgeAgent(BaseAgent):
    name = "knowledge"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        intake = self.memory.read_note(f"{message_id}_intake")
        raw = self.memory.read_message(message_id)
        hits = search_kb(f"{intake}\n{raw}")
        hit_text = "\n\n".join(f"### {n}\n{snip}" for n, _, snip in hits) or "(no KB hits)"
        user = f"Message {message_id}\n\n## Intake\n{intake}\n\n## KB\n{hit_text}\n\nSelect knowledge."
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{message_id}_kb", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        result.artifacts["hits"] = [h[0] for h in hits]
        return result
