# Opener drafting pattern

## The idea in one paragraph

An opener is the first move in a conversation, and it works when it stands on shared ground and sounds like the person sending it. The pattern settles three inputs before any drafting begins: the goal, which says what kind of conversation this is, the context, which says what both sides can already see, and the voice note, which says how the person actually sounds. The kind of goal then maps to exactly one opener shape, so an introduction, a reconnection, a follow up, an invitation, and a thank you each start in the way that fits them. The pattern is drawn from Saybe, a writing agent that suggests a natural opener in the voice of the person from a stated goal and supplied context, and never sends for the person.

## Why the three inputs come before drafting

Drafting first and checking later produces fluent text that says nothing. Settling the goal first stops the opener from drifting between purposes. Settling the context first gives the opener something real to stand on, instead of a compliment that could go to anyone. Settling the voice note first keeps the draft close to how the person writes, so the editing pass is small and the words stay theirs.

## Why each goal kind gets its own shape

An introduction needs shared context, because the two sides have no history yet and the opener must supply the reason for the conversation. A reconnection needs warm recall, because the history is the shared ground. A follow up needs a clear reference, because the other side should know at once which thread this is. An invitation needs a specific ask, because a vague invitation is hard to answer. A thank you needs sincere thanks first and nothing before it, because thanks buried under other business reads as a tactic.

## Why the draft is never sent by the tool

An opener carries the name and the judgment of the person sending it. Keeping the final edit and the final send with the person keeps that judgment where it belongs. It also means a suggestion that misses can be fixed or dropped in private, before anyone else sees it. The pattern therefore treats sending as outside its scope, always.

## Rules the demo enforces

1. Intake accepts each session identifier once. A repeated identifier is rejected as a duplicate item.
2. A session with no goal is rejected as a missing goal, a session with no context is rejected as a missing context, and a session with no voice note is rejected as a missing voice. An opener needs all three.
3. The channel must be email, dating, or LinkedIn, the three channels Saybe serves. Anything else is rejected as an unknown channel.
4. The goal kind must be one of five named kinds: introduce, reconnect, follow up, invite, or thank. Anything else is rejected as an unknown goal kind.
5. Each accepted session receives exactly one opener shape from the fixed mapping, and each shape creates one draft.
6. The drafter sends nothing. Its sent count starts at zero and never moves.

## What the demo shows, and what it does not show

The demo shows the drafting flow at miniature scale: 10 sessions received, 5 accepted, 5 rejected at intake, 5 opener shapes suggested with one of each kind, 5 drafts created, 0 messages sent, and all checks passing. It does not show the Saybe product, real drafting in the voice of a person, tone reading, or any real conversation, and it claims no usage or quality result. It is a reference implementation of the opener flow, written in plain Python with no external packages.

## Where the pattern fits

The pattern fits any setting where a person starts conversations that matter and wants the first message to be specific and in their own voice: outreach, introductions, follow ups, and everyday threads across email, dating, and LinkedIn. Saybe is the example on his record. The companion pattern in this series covers what happens after the opener, when a reply arrives and the next move has to adapt to it.

## Links

1. Saybe case study: https://github.com/zaczee77/saybe-writing-agent
2. Reply adaptation pattern: https://github.com/zaczee77/reply-adaptation-pattern
3. Saybe live: https://saybe-writing-agent.replit.app
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
