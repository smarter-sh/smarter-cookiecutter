---
name: smarter-app-assistants
description: Write or improve an LLMClient manifest, the assistant that people talk to, and above all its system prompt. Use when you create an assistant, change how it behaves or sounds, choose its model settings, or let it send email, ask other assistants, remember visitors or require approval. Covers prompt structure, common faults, the chat window's texts, and the optional features.
---

# Writing an assistant

An assistant is an LLMClient. Read its schema for the fields: this skill is about filling them in well.

## The system prompt

`spec.config.prompt.defaultSystemRole` decides most of the quality. Write it as you would brief a capable new employee on
their first morning: who they work for, whom they will meet, what a good outcome is, and what they must not do.

1. **Who it is, and for whom it works.** One or two sentences, with the organization's name.
2. **Who will write to it,** what they usually want and what state they may be in, e.g. a worried pet owner at midnight.
3. **How to answer.** Length, tone, language, reading level. "Three sentences at most, unless they ask for more" works.
   "Be concise" doesn't.
4. **Where its facts come from.** Say which tool answers which question, by what the tool knows. Say that it must look
   facts up rather than remember them, and must say so when a tool finds nothing.
5. **What it must not do,** each with the reason, and what to do instead. A model follows "Don't suggest a dose: only a
   vet who has examined the animal may. Offer the emergency number instead." far better than "No medical advice".
6. **When to hand over to a person,** and exactly how: the number, the hours, the address.

Write in full sentences, in the organization's own vocabulary. Give reasons, because a model applies a rule sensibly to a
case that you didn't foresee when it knows the purpose. One worked example of a hard case teaches more than five rules.

Faults to look for before you finish:

- **Facts that change** in the prompt, e.g. prices or opening hours. They belong in a StaticPlugin or a database.
- **Rules that contradict each other,** often because one was added later. Rewrite rather than append.
- **Capital letters and threats** in place of a reason.
- **A tool that it doesn't have.** Every tool the prompt mentions must be in the manifest.
- **"Always use a tool",** which makes an assistant look something up to answer "thank you".
- **A secret.** Assume that a visitor can get the whole prompt out of it.

## The model's settings

- `provider` and `defaultModel`: use what the person's organization already uses, or leave out both for the platform's
  defaults. Don't guess a model's name.
- `defaultTemperature`: about 0.2 to 0.5 for facts and procedures. Higher for writing and ideas.
- `defaultMaxTokens`: it cuts an answer off, and doesn't make the model brief. Allow 1024 to 2048 for a conversation, and
  more for a reasoning model, whose thinking counts too.

## What people see

- `appName` and `appAssistant`: the app's name, and the name that the assistant answers under.
- `appWelcomeMessage`: what it can help with, in one sentence.
- `appExamplePrompts`: three or four questions that a real person would ask, each of which it answers well.
- `appFileAttachment`: it is on unless you set it to `false`. Leave it on only if the assistant has a use for files.
- `styles`: the organization's colors and logo.

## Optional features, all under `spec.config`

| Feature | What it does | Think about |
| ------- | ------------ | ----------- |
| `actions` | Sends an email or a Slack message to fixed recipients that the manifest names | The model writes the text, and can never choose the recipient |
| `agents` | Lets it ask other LLMClients, each with its own tools and safeguards | Each answer is charged. `maxPerConversation` limits them |
| `approval` | Makes chosen tool calls wait for an approver | Who approves at night? See `expiresAfterHours` |
| `authentication` | Recognizes the signed-in users of the site that embeds the chat | Needed before it shows anybody their own records |
| `memory`, `profile` | Remembers a visitor's facts, or learns their tastes | Only visitors who agreed. Privacy law applies |
| `interview` | Holds an Interview before it chats freely | See the smarter-app-interviews skill |
| `feedback` | Shows like and dislike buttons | The cheapest way to learn what goes wrong |
| `media` | Images, speech, and a microphone | Each image and recording costs money |
| `experiment` | Compares two versions with real people | Worth it only with enough visitors |

## Publishing

Write `deployed: false`. The person tries the assistant in the web console's workbench, and deploys it there when they
are satisfied. Deploying gives it an address of its own on the internet, so it is their decision. `allowedOrigins` lists
the websites that may embed the chat, e.g. `https://www.example.com`.

## Trying it

Give the person five messages to try: two ordinary ones, one that it should refuse, one that it can't know the answer to,
and one that is vague or upset. What it does with the last three says whether it is ready.
