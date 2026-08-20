# Agentic Client Inquiry Bot

Multi agent system for **client email and chat inquiries**: intake, channel detect, classify, knowledge lookup, reply draft, escalation, policy check, and a human send gate.

This drafts responses. It does not send email or chat messages unless you connect a real channel and pass the human gate.

## Quick start

```bash
cd agentic_client_inquiry_bot
python3 run_inquiry.py --message M-2001 --offline
```

Live (optional):

```bash
export ANTHROPIC_API_KEY=sk-...
python3 run_inquiry.py --message M-2001 --live
```

## Agents

| Agent | Role |
|-------|------|
| Intake | Normalize the client message |
| Channel | Email vs chat cues and reply style |
| Classifier | Intent, priority, language tone |
| Knowledge | Match FAQ and policy snippets |
| Responder | Draft the client reply |
| Escalator | When to hand off to a human |
| Policy | Commitments and privacy checks |
| QA | Final quality before send gate |

## Human gate

Nothing is approved to send unless you pass `--ship`.
