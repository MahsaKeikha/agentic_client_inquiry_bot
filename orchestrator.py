from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import InquiryMemory
from llm_client import LLMClient
from agents.intake_agent import IntakeAgent
from agents.channel_agent import ChannelAgent
from agents.classifier_agent import ClassifierAgent
from agents.knowledge_agent import KnowledgeAgent
from agents.responder_agent import ResponderAgent
from agents.escalator_agent import EscalatorAgent
from agents.policy_agent import PolicyAgent
from agents.qa_agent import QAAgent


@dataclass
class InquiryRunReport:
    message_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True

    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[inquiry-bot] {msg}")


class InquiryOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = InquiryMemory()
        self.llm = LLMClient(self.config)
        self.intake = IntakeAgent(self.config, self.memory, self.llm)
        self.channel = ChannelAgent(self.config, self.memory, self.llm)
        self.classifier = ClassifierAgent(self.config, self.memory, self.llm)
        self.knowledge = KnowledgeAgent(self.config, self.memory, self.llm)
        self.responder = ResponderAgent(self.config, self.memory, self.llm)
        self.escalator = EscalatorAgent(self.config, self.memory, self.llm)
        self.policy = PolicyAgent(self.config, self.memory, self.llm)
        self.qa = QAAgent(self.config, self.memory, self.llm)

    def run(self, message_id: str, *, ship: bool = False) -> InquiryRunReport:
        report = InquiryRunReport(message_id=message_id)
        pipeline = [
            ("intake", lambda: self.intake.run(message_id)),
            ("channel", lambda: self.channel.run(message_id)),
            ("classifier", lambda: self.classifier.run(message_id)),
            ("knowledge", lambda: self.knowledge.run(message_id)),
            ("responder", lambda: self.responder.run(message_id)),
            ("escalator", lambda: self.escalator.run(message_id)),
            ("policy", lambda: self.policy.run(message_id)),
            ("qa", lambda: self.qa.run(message_id)),
        ]
        for name, fn in pipeline:
            r = fn()
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(
                f"{message_id}_APPROVED_TO_SEND.txt",
                f"Human approved send for {message_id}. Connect to email/chat APIs only after approval.\n",
            )
            report.log("APPROVED TO SEND flag written")
        else:
            report.log("HUMAN SEND GATE: review draft + QA, then --ship if sending")
        return report
