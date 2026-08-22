# F14 | Agentic Client Inquiry Bot

A reference implementation of a governed multi-agent system for client email and chat inquiries. The repository demonstrates how specialized agents can collaborate across message intake, channel detection, intent classification, knowledge retrieval, response drafting, escalation, policy review, QA, and a final human send gate.

This repository is part of the Agentic AI Library and is intended for education, engineering practice, architecture study, client-service prototyping, and adaptation into larger communication systems.

## What this system does

The workflow starts from an inbound client message and turns it into a reviewed response package. It separates message interpretation, channel-specific style, knowledge retrieval, response composition, escalation, and policy checking so each responsibility can be inspected independently.

A typical run can normalize the message, identify whether the context resembles email or chat, classify intent and priority, retrieve relevant FAQ or policy material, draft a response, determine whether a human handoff is needed, check commitments and privacy concerns, and produce a QA report before the send gate.

## Multi-agent architecture

| Agent | Responsibility | Typical output |
|---|---|---|
| Intake Agent | Normalize the client message and extract essential context | intake note |
| Channel Agent | Identify channel cues and appropriate response style | channel note |
| Classifier Agent | Determine intent, priority, and tone requirements | classification note |
| Knowledge Agent | Retrieve relevant FAQ, policy, and support information | knowledge note |
| Responder Agent | Draft the client-facing response | reply draft |
| Escalator Agent | Decide when specialist or human intervention is needed | escalation note |
| Policy Agent | Check privacy, commitments, and communication constraints | policy review |
| QA Agent | Perform the final response-quality review | QA report |

## Workflow

A typical message follows this sequence:

1. Intake normalizes the message.
2. Channel detection establishes communication style.
3. Classification identifies intent and priority.
4. Knowledge retrieval gathers supporting information.
5. Response drafting prepares the proposed reply.
6. Escalation logic determines whether the case should be handed off.
7. Policy review checks sensitive or binding language.
8. QA performs the final review.
9. The workflow stops before sending unless a human explicitly passes the gate.

## Repository structure

```text
agentic_client_inquiry_bot/
  README.md
  config.py
  memory.py
  llm_client.py
  orchestrator.py
  run_inquiry.py
  agents/
    intake_agent.py
    channel_agent.py
    classifier_agent.py
    knowledge_agent.py
    responder_agent.py
    escalator_agent.py
    policy_agent.py
    qa_agent.py
  tools/
  checklists/send_gate.md
  examples/sample_inbox/
    messages/
    kb/
    notes/
    drafts/
    exports/
```

## Quick start

```bash
python3 run_inquiry.py --message M-2001 --offline
```

Live execution:

```bash
export ANTHROPIC_API_KEY=your_key_here
python3 run_inquiry.py --message M-2001 --live
```

Offline mode is useful for inspecting orchestration and artifact flow without an external model API.

## Inputs and outputs

Typical inputs include an inbound message, client identity or account context, communication channel, FAQ or knowledge-base content, business policies, escalation rules, and privacy constraints.

The sample workflow produces artifacts such as:

```text
notes/M-2001_intake.md
notes/M-2001_channel.md
notes/M-2001_classification.md
notes/M-2001_kb.md
notes/M-2001_escalation.md
notes/M-2001_policy.md
drafts/M-2001_reply.md
exports/M-2001_qa_report.md
```

The system prepares responses. It does not independently send email or chat messages, create binding commitments, change client records, or execute account actions.

## Human send gate

The repository includes `checklists/send_gate.md` as the release boundary. Before sending, a human should verify factual accuracy, knowledge-source relevance, privacy, tone, unresolved escalation flags, and any language that could create a business, contractual, or service commitment.

Passing `--ship` records human approval within the workflow. A real deployment should still route outbound communication through the organization's authorized messaging controls.

## Governance boundaries

A production adaptation should not autonomously disclose sensitive information, commit pricing or contract terms, promise unsupported capabilities, make legal representations, bypass escalation, or send messages outside the configured approval policy.

## How to use this repository as a reference

Reusable patterns include channel-aware response design, retrieval before drafting, explicit escalation, separate policy review, independent QA, artifact-based case memory, and a human gate before external communication.

## Extension points

Common extensions include Gmail or chat connectors, CRM context, multilingual routing, retrieval systems, approved response templates, customer identity and authorization checks, SLA logic, sentiment tracking, audit trails, message versioning, and outbound delivery behind explicit approval.

## Evaluation strategy

Useful evaluation dimensions include intent-classification accuracy, knowledge-retrieval relevance, response factuality, escalation precision, privacy violations, unsupported commitments, tone quality, QA defect detection, and correct enforcement of the send gate.

## Appropriate use

Good uses include client-service workflow prototyping, internal communications tooling, support architecture education, and research into governed multi-agent messaging systems.

## Design principle

An inbound client message is not just a writing task. Intent, channel, evidence, policy, escalation, and release authority are separate concerns. Modeling those concerns as specialized agents produces clearer handoffs and safer external communication.
