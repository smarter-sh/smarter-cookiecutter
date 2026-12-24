---
name: smarter-app-interviews
description: Build a conversation with fixed steps, e.g. a survey, quiz, order, booking, application, triage, sign-off, poll or checklist. Use when an app must ask the same questions every time, check each answer, compute a price or a score, or send a complete record somewhere. Covers Interview modes, steps and rules, Catalogs, validation, and submitting the record.
---

# Interviews and Catalogs

A model that is told to "ask for the name, the date and the phone number" sometimes forgets one. An Interview doesn't:
Smarter asks each step, checks the answer, and saves the record. The model talks around it.

Use one when a missing or wrong answer has a cost. Leave it out when a person would find a form tiresome, and a short
conversation gets there.

## Choose the mode

| Mode | For |
| ---- | --- |
| `survey` | Opinions and feedback |
| `quiz` | Questions with right answers, and a score |
| `order` | Buying things, with prices that Smarter computes |
| `booking` | Appointments and reservations |
| `application` | Collecting what a decision needs |
| `triage` | Sending people to the right place by their answers |
| `attestation` | Confirming that something was read, or is true |
| `poll` | One quick vote, with totals |
| `checklist` | Working through required items |

## Write the steps

- Ask the fewest questions that do the job. For each one, know who uses the answer and for what.
- One thing for each step, in the words of the person who answers.
- Use `multipleChoice` when the answers are known, and `allowOther` when your list may be incomplete.
- Use a `field` with a `format` (`email`, `phone`, `date`, `datetime`, `number`, `address`, `url`) so that Smarter checks
  it. Give a `datetime` its `timezone`, and `future: true` for an appointment.
- Set `required: false` for what isn't needed.
- `next` chooses the following step by the answer. The first rule that matches wins, and without one the next step in the
  list follows. `goTo: end` finishes. Follow every path to its end before you finish.

A `quiz` step says which options are `correct`, or has a `rubric` by which the model grades a written answer. An `outcome`
step ends a triage, and its `route` says where the record goes.

## Orders

Put products and prices in a Catalog, and name it in `spec.order.catalog`. Smarter then takes every price from the Catalog,
so nobody can talk the assistant into a discount. Prices are strings, e.g. `"12.00"`. A modifier group's `min` and `max`
say how many of its options a person picks, and `pricing` says whether an option's price is added to the item's or
replaces it.

## Sending the record

Without `spec.submit`, the record is only saved in Smarter, where the owner reads it. With `submit.tool`, which
the modes `order`, `booking`, `application`, `triage` and `checklist` accept, Smarter sends it to one of the LLMClient's tools once the person finishes, e.g. an ApiPlugin of a booking system. The tool must be listed in
the LLMClient too. The LLMClient names the Interview in `spec.config.interview`.
