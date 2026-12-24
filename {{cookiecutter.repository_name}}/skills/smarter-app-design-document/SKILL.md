---
name: smarter-app-design-document
description: Write or revise docs/Design.md, the design document of a Smarter application. Use when you start the document, when a decision or requirement changes it, or when you review whether it is complete. Covers its sections, its reader, how to record decisions and open questions, and the list of the app's resources.
---

# The design document

`docs/Design.md` is what the person who owns the app reads, approves and shows to colleagues. It is also what the next
developer, or the next AI assistant, reads before touching a manifest. Its reader is intelligent, busy, and has never seen
Smarter.

## Its sections

The document starts from the repository's template, which already has these sections, each with a comment that says what
belongs in it. Fill them in, delete each comment as you replace it, and keep the headings.

| Section | What makes it good |
| ------- | ------------------ |
| The introduction | What the app is and why it is worth building, in three or four sentences |
| Goals, and what it won't do | Each goal can be checked. The second list prevents more arguments than the first |
| Who it serves | Each group, where they use it, and what they need |
| The organization | Accounts, and who owns what. Keep it only if departments own resources of their own |
| Applications | For each assistant: whom it serves, what it answers, what it must refuse, its tools and safeguards |
| Data and tools | Each source: where it is kept, who looks after it, and who may read it |
| The resources | Which resource uses which, starting from each LLMClient, with its kind, name and job |
| Governance | Secrets, sharing, Guardrails, Budgets and review, with the names of those responsible |
| Decisions | The date, what was decided and why. Say what the alternatives were |

Add an **Open questions** section at the end while there are any, each with who can answer it.

A small app needs a short document. Delete a section that has nothing to say about this app, e.g. The organization.

## Writing it

- Write complete sentences in the person's own vocabulary, and define any technical term in a clause.
- State what is decided as fact. Put what isn't decided under the open questions, not in the text with "might" or "TBD".
- Record a reason in the person's terms: "because the regulator requires it", not "for compliance".
- Keep it short enough to read in ten minutes. Settings and field values belong in the manifests.
- Name no password, key, customer or patient.

## Keeping it true

The document and the manifests must agree. When a manifest is added, renamed or removed, change "The parts" with it. When a
decision is reversed, replace it and say what changed the decision, so that nobody argues it again.
