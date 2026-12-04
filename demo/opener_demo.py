"""Reference demo: a small opener drafting helper.

Every sample identifier and value in this file is invented.
The demo models one idea behind Saybe: a conversation starts from a
goal, supplied context, and a short note on the voice of the person.
The kind of goal decides the shape of the opener. An introduction
opens with shared context. A reconnection opens with warm recall.
A follow up opens with a clear reference. An invitation opens with
a specific invitation. A thank you opens with sincere thanks.
Every suggested opener becomes a draft for the person to edit, and
the demo sends nothing. It is not the Saybe product and it calls
no network.
"""


CHANNELS = ("email", "dating", "linkedin")

OPENER_SHAPES = {
    "introduce": "open with shared context",
    "reconnect": "open with warm recall",
    "follow_up": "open with clear reference",
    "invite": "open with specific invitation",
    "thank": "open with sincere thanks",
}


class OpenerDrafter:
    def __init__(self):
        self.sessions = []
        self.openers = {}
        self.drafts = 0
        self.sent = 0
        self.rejected = []

    def add_sessions(self, sessions):
        for session in sessions:
            session_id = session.get("id", "")
            if not session_id or not str(session_id).strip():
                self.rejected.append("missing identifier")
                continue
            if any(existing["id"] == session_id for existing in self.sessions):
                self.rejected.append("duplicate item")
                continue
            if not session.get("goal"):
                self.rejected.append("missing goal")
                continue
            if session.get("channel") not in CHANNELS:
                self.rejected.append("unknown channel")
                continue
            if not session.get("context"):
                self.rejected.append("missing context")
                continue
            if not session.get("voice"):
                self.rejected.append("missing voice")
                continue
            if session.get("goal_kind") not in OPENER_SHAPES:
                self.rejected.append("unknown goal kind")
                continue
            self.sessions.append(session)

    def draft_all(self):
        for session in self.sessions:
            session_id = session["id"]
            shape = OPENER_SHAPES[session["goal_kind"]]
            self.openers[session_id] = shape
            self.drafts += 1
        return self.openers

    def count(self, shape):
        return sum(1 for value in self.openers.values() if value == shape)


SAMPLE_SESSIONS = [
    {"id": "S001", "goal": "meet a fellow builder", "channel": "linkedin",
     "context": "both attended the same product meetup", "voice": "warm and brief",
     "goal_kind": "introduce"},
    {"id": "S002", "goal": "restart an old thread", "channel": "email",
     "context": "spoke last spring about payments work", "voice": "warm and brief",
     "goal_kind": "reconnect"},
    {"id": "S003", "goal": "check on a shared document", "channel": "email",
     "context": "sent notes last week and heard nothing back", "voice": "clear and calm",
     "goal_kind": "follow_up"},
    {"id": "S004", "goal": "arrange a short coffee chat", "channel": "linkedin",
     "context": "they asked about his current building work", "voice": "warm and brief",
     "goal_kind": "invite"},
    {"id": "S005", "goal": "thank a mentor for advice", "channel": "email",
     "context": "their advice shaped a recent product decision", "voice": "sincere and short",
     "goal_kind": "thank"},
    {"id": "S002", "goal": "restart an old thread", "channel": "email",
     "context": "a repeated copy of an earlier session", "voice": "warm and brief",
     "goal_kind": "reconnect"},
    {"id": "S007", "goal": "", "channel": "email",
     "context": "an old thread with no stated aim", "voice": "warm and brief",
     "goal_kind": "introduce"},
    {"id": "S008", "goal": "say hello again", "channel": "email",
     "context": "", "voice": "warm and brief", "goal_kind": "reconnect"},
    {"id": "S009", "goal": "share a short update", "channel": "email",
     "context": "a project both sides follow", "voice": "",
     "goal_kind": "follow_up"},
    {"id": "S010", "goal": "start a thread", "channel": "email",
     "context": "a shared interest in product work", "voice": "warm and brief",
     "goal_kind": "pitch"},
]


def main():
    received = len(SAMPLE_SESSIONS)
    drafter = OpenerDrafter()
    drafter.add_sessions(SAMPLE_SESSIONS)
    accepted = len(drafter.sessions)
    openers = drafter.draft_all()

    reasons = []
    for reason in drafter.rejected:
        if reason not in reasons:
            reasons.append(reason)

    print("Sessions received: %d" % received)
    print("Sessions accepted: %d" % accepted)
    print("Shared context openers: %d" % drafter.count("open with shared context"))
    print("Warm recall openers: %d" % drafter.count("open with warm recall"))
    print("Clear reference openers: %d" % drafter.count("open with clear reference"))
    print("Specific invitation openers: %d" % drafter.count("open with specific invitation"))
    print("Sincere thanks openers: %d" % drafter.count("open with sincere thanks"))
    print("Drafts created: %d" % drafter.drafts)
    print("Messages sent: %d" % drafter.sent)
    print("Rejection reasons: %s" % ", ".join(reasons))
    for session_id in sorted(openers):
        print("%s: %s" % (session_id, openers[session_id]))

    assert received == 10
    assert accepted == 5
    assert drafter.count("open with shared context") == 1
    assert drafter.count("open with warm recall") == 1
    assert drafter.count("open with clear reference") == 1
    assert drafter.count("open with specific invitation") == 1
    assert drafter.count("open with sincere thanks") == 1
    assert drafter.drafts == 5
    assert drafter.sent == 0
    assert openers["S001"] == "open with shared context"
    assert openers["S002"] == "open with warm recall"
    assert openers["S003"] == "open with clear reference"
    assert openers["S004"] == "open with specific invitation"
    assert openers["S005"] == "open with sincere thanks"
    assert "duplicate item" in reasons
    assert "missing goal" in reasons
    assert "missing context" in reasons
    assert "missing voice" in reasons
    assert "unknown goal kind" in reasons
    print("All checks passed.")


if __name__ == "__main__":
    main()
