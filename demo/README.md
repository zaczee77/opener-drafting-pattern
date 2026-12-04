# Demo: opener drafting flow

A small reference demo of the opener flow behind Saybe: each session carries a goal, a channel, supplied context, and a voice note, the goal kind is named as one of five kinds, and each accepted session ends with exactly one opener shape, a draft, and nothing sent.

## How to run it

From the repository root, or from this folder:

```
python3 demo/opener_demo.py
```

Plain Python, no external packages, no network calls.

## What it does

1. It feeds 10 invented conversation sessions into an opener drafter.
2. It accepts 5 sessions and rejects 5 at intake, for a duplicate item, a missing goal, a missing context, a missing voice note, and an unknown goal kind.
3. It names the goal kind for each accepted session and applies the fixed mapping: introduce opens with shared context, reconnect opens with warm recall, follow up opens with a clear reference, invite opens with a specific invitation, and thank opens with sincere thanks.
4. It reports one opener shape of each kind, 5 drafts created, and 0 messages sent, with the shape for each session printed by identifier.
5. All of its built in checks pass.

## What it printed when it was tested

Sessions received 10, sessions accepted 5, one opener shape of each kind, drafts created 5, and messages sent 0. Rejection reasons were duplicate item, missing goal, missing context, missing voice, and unknown goal kind. S001 opened with shared context, S002 opened with warm recall, S003 opened with a clear reference, S004 opened with a specific invitation, and S005 opened with sincere thanks. All checks passed.

## What the sample data is

Every session identifier, goal, context note, voice note, and goal kind in `opener_demo.py` is invented sample data written only to exercise the flow. Nothing here is a real conversation, a real message, or real product behaviour. A real system would add drafting the actual words in the voice of the person, reading tone in a reply, and the history of a long conversation. None of that is modeled here, and the demo calls no network and sends nothing.

## Files

1. `opener_demo.py`: the demo. The drafter class, the intake rules, the goal kind mapping, the sample sessions, and the built in assertions.
2. `README.md`: this file.
