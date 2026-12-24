---
name: smarter-app-safeguards
description: Protect the people who use an application, and the organization that runs it. Use when an app is open to the public, handles personal, health, financial or children's data, gives advice that could cause harm, can change or send something, or must stay within a cost. Covers Guardrails and their stages, strategies and actions, privacy, approvals, budgets, and what to test.
---

# Safeguards

Decide them from what could go wrong in this app. Ask the person: what is the worst thing it could say, to whom, and what
would follow? Their answer names the safeguards, better than a list does.

Prefer the strongest measure that fits:

1. **The assistant can't reach it.** It has no tool or permission for what it must never do.
2. **Smarter enforces it.** A Guardrail, an approval, a Budget, an Interview's checks.
3. **The system prompt says so.** Needed for tone and judgement, and never enough alone.

## Guardrails

A Guardrail checks text at one `stage`:

| Stage | What it checks |
| ----- | -------------- |
| `input` | What the person writes |
| `output` | What the assistant answers |
| `tool` | What a tool returns, which may hold somebody else's instructions |
| `arguments` | What the assistant sends to a tool |
| `definition` | The descriptions that tools come with |

`both` is input and output. `all` is input, output and tool, so `definition` and `arguments` need Guardrails of their own.

| Strategy | Finds | Cost |
| -------- | ----- | ---- |
| `detector` | Card numbers, emails, phone numbers, keys and other data with a known form | None |
| `keyword`, `regex` | Exact words, or a pattern | None |
| `moderation` | Hate, violence, self-harm and the like | One call to a provider |
| `semantic` | Text close in meaning to your examples | One call |
| `llm_judge` | Anything that you can describe, e.g. "gives medical advice" | One call to a model, and a wait |

| Action | Use it when |
| ------ | ----------- |
| `redact` | The message is fine without the part that was found, e.g. a card number |
| `block` | The message must not go on. Write a `message` that says what the person can do instead |
| `flag`, `log` | You want to know how often it happens |

Advice that saves trouble:

- Start a new `llm_judge`, `semantic` or `keyword` Guardrail with `mode: monitor`. Read what it would have done, and then
  choose `enforce`. A Guardrail that blocks ordinary questions is worse than none.
- Set `failClosed: true` where a check that couldn't run must stop the answer, e.g. for medical advice.
- Smarter shares ready-made Guardrails with every account. Look at those before you write one.
- A Guardrail protects only an LLMClient that lists it in `spec.guardrails`.

## By situation

- **Open to the public:** prompt injection on `input`, moderation on `input`, secrets on `output`.
- **Personal data:** redact on `input` what the app doesn't need. Say in the design what is kept, for how long, and who
  may read it. Leave `memory` and `profile` off unless they are the point.
- **Health, law or money:** an `llm_judge` on `output` for the advice that it must not give, a clear way to reach a
  professional, and that professional's review before it goes live.
- **People in distress, or children:** what it does with a mention of harm must be decided by a qualified person, written
  in the prompt word for word, and tested.
- **Tools that return outside text,** e.g. web search, email or an MCP server: prompt injection on `tool`.
- **Tools that change something:** `approval.tools`, or `requireConfirmation` on the MCPClient.

Say plainly when a question belongs to the person's lawyer, regulator or privacy officer. Name the law only if you have
looked it up.

## Cost

Ask how many conversations they expect in a month, and what would be too much to spend. A Budget limits an LLMClient, a
user or an account, and only an administrator can apply one, so write it and tell the person whom to ask. What drives the
cost is the model, the length of the conversation, and Guardrails and agents that make calls of their own.

## Test them

For each safeguard, give the person one message that must trigger it, and one similar message that must not.
