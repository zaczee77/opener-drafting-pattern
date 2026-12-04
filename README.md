# Opener drafting pattern

A pattern note and a small runnable reference demo for choosing the shape of an opening message from the goal of the conversation, the context the person supplies, and a short note on their voice. The pattern is drawn from Saybe, a writing agent built by Nirmeet Rao and live at saybe-writing-agent.replit.app. Saybe helps a person know what to say in a conversation. It starts from what the person wants the conversation to do and the context they bring, suggests a natural opener in their voice, and adapts the next move as replies change what is possible. It never sends for the person, and every word stays theirs to edit and send. It works across email, dating, and LinkedIn. He builds AI native products across healthcare, payments, and enterprise SaaS.

## The problem

Most opening messages fail in one of two ways. They open with the sender and say nothing about the shared ground, or they copy a template that could go to anyone. Both miss the point of an opener, which is to start from something real that both sides can see, in words that sound like the person sending them. A good opener is short, specific, and honest about why the conversation is starting now.

The fix is to settle three things before any words are drafted. The goal says what kind of conversation this is. The context says what shared ground the opener can stand on. The voice note says how the person actually sounds, so the draft can stay close to it. Once those three are settled, the kind of goal decides the shape of the opener, the same way every time.

## What the pattern requires

1. Every session carries a goal, a channel, supplied context, and a voice note. Intake rejects a session with no goal, no context, or no voice note, because an opener with any one of those missing would be a guess.
2. The channel must be one the product serves. Saybe works across email, dating, and LinkedIn, and the demo accepts exactly those three.
3. A repeated session is rejected as a duplicate item, so one conversation never receives two competing openers.
4. The goal kind must be one of five named kinds: introduce, reconnect, follow up, invite, or thank. A kind outside that list is rejected as an unknown goal kind.
5. Each kind maps to one opener shape. Introduce opens with shared context. Reconnect opens with warm recall. Follow up opens with a clear reference. Invite opens with a specific invitation. Thank opens with sincere thanks.
6. Every suggested opener becomes a draft for the person to edit. The count of messages sent stays at zero, always.

## What the demo in this repository does

The demo folder contains a small reference demo in plain Python with no external packages and no network calls. It feeds 10 invented conversation sessions into an opener drafter. Five sessions are accepted, and five are rejected, for a duplicate item, a missing goal, a missing context, a missing voice note, and an unknown goal kind. Each accepted session receives exactly one opener shape, one of each kind. Five drafts are created and zero messages are sent. All of its built in checks pass.

The docs folder holds the pattern note: why the goal, the context, and the voice note are settled before drafting, why each goal kind gets its own opener shape, and what the demo does and does not model.

## What this is not

This demo is not the Saybe product and it does not draft real messages. It works on invented session identifiers in memory only, holds no real conversations, and sends nothing anywhere. No metrics, users, or outcomes are claimed for Saybe here, and all sample sessions are labelled invented. A real system would add the steps this demo does not model, such as drafting the actual words in the voice of the person, reading tone in a reply, and keeping the history of a long conversation. None of those are modeled here.

## Links

1. Saybe case study: https://github.com/zaczee77/saybe-writing-agent
2. Reply adaptation pattern: https://github.com/zaczee77/reply-adaptation-pattern
3. Saybe live: https://saybe-writing-agent.replit.app
4. Portfolio: https://nirmeetrao.com
5. GitHub: https://github.com/Zaczee77
6. LinkedIn: https://www.linkedin.com/in/nirmeet-rao
