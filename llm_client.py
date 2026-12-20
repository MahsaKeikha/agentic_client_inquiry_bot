from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (
            config.api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self._client = None
        if not self.offline:
            try:
                import anthropic

                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text,
            model=model,
            offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        role = "general"
        s = system.lower()
        for key in (
            "intake",
            "channel",
            "classif",
            "knowledge",
            "respond",
            "escalat",
            "policy",
            "qa",
        ):
            if key in s:
                role = {
                    "classif": "classifier",
                    "respond": "responder",
                    "escalat": "escalator",
                }.get(key, key)
                break
        m = re.search(r"(M-\d+)", user)
        mid = m.group(1) if m else "M-XXXX"
        templates = {
            "intake": (
                f"## Intake {mid}\n- Client goal: pricing and plan question\n"
                f"- Key facts requested: team size, billing cycle\n"
            ),
            "channel": (
                f"## Channel {mid}\n- Detected: email style\n"
                f"- Reply style: complete sentences, greeting and sign off\n"
            ),
            "classifier": (
                f"## Classification {mid}\n- Intent: sales pre purchase\n"
                f"- Priority: P3\n- Sentiment: neutral curious\n"
            ),
            "knowledge": (
                f"## Knowledge hits {mid}\n- kb_pricing.md matched\n"
                f"- Share public plan tiers only. No custom discounts offline.\n"
            ),
            "responder": (
                f"## Draft reply {mid}\n\n"
                f"Hi, thanks for reaching out. Our standard plans are listed on the pricing page. "
                f"For a team of your size, the Team plan is usually the fit. "
                f"If you share your seat count and preferred billing cycle, I can confirm the right tier.\n"
            ),
            "escalator": (
                f"## Escalation {mid}\n- Escalate now: no\n"
                f"- Escalate if: enterprise contract or legal terms requested\n"
            ),
            "policy": (
                f"## Policy check {mid}\n- No guaranteed SLA credits promised\n"
                f"- No internal pricing sheets attached\n- Result: PASS with review\n"
            ),
            "qa": (
                f"## QA {mid}\n- Clear next step: yes\n- Ready to send: pending human approval\n"
            ),
            "general": f"[offline inquiry bot] {user[:200]}\n",
        }
        text = templates.get(role, templates["general"])
        return LLMResponse(
            text=text,
            model="offline-standin",
            offline=True,
            usage={"input_tokens": 0, "output_tokens": len(text.split())},
        )
