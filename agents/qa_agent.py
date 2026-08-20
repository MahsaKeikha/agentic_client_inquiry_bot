from agents.base import BaseAgent, AgentResult
from tools.checklist_tools import load_checklist, checklist_report

SYSTEM = """You are the QA agent for client replies.
Check clarity, correctness against KB, and tone. Recommend send or revise.
"""


class QAAgent(BaseAgent):
    name = "qa"

    def run(self, message_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Message {message_id}\n\n## Reply\n{self.memory.read_draft(f'{message_id}_reply')}\n\n"
            f"## Policy\n{self.memory.read_note(f'{message_id}_policy')}\n\n"
            f"## Escalation\n{self.memory.read_note(f'{message_id}_escalation')}\n\nQA review."
        )
        resp = self._complete(SYSTEM, user)
        items = load_checklist("send_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{message_id}_qa_report.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        result.add("QA complete. human send gate required")
        return result
