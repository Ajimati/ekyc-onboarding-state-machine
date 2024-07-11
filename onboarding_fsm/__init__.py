"""An eKYC onboarding journey as a transition table."""

__all__ = ["TRANSITIONS", "allowed_events", "next_state", "run_events"]

TRANSITIONS = {
    "started": {"start_capture": "document_capture"},
    "document_capture": {"document_captured": "document_check", "abandoned": "abandoned"},
    "document_check": {"document_ok": "selfie", "document_bad": "document_capture", "document_suspect": "manual_review"},
    "selfie": {"selfie_captured": "liveness", "abandoned": "abandoned"},
    "liveness": {"liveness_pass": "face_match", "liveness_fail": "selfie", "liveness_suspect": "manual_review"},
    "face_match": {"match": "screening", "no_match": "rejected", "match_uncertain": "manual_review"},
    "screening": {"clear": "approved", "hit": "manual_review"},
    "manual_review": {"approve": "approved", "reject": "rejected"},
    "approved": {},
    "rejected": {},
    "abandoned": {},
}


def allowed_events(state):
    return sorted(TRANSITIONS.get(state, {}))


def next_state(state, event):
    if state not in TRANSITIONS:
        return {"ok": False, "state": state, "error": "unknown state %r" % state}
    target = TRANSITIONS[state].get(event)
    if target is None:
        return {"ok": False, "state": state, "error": "event %r is not allowed in state %r" % (event, state)}
    return {"ok": True, "state": target, "error": None}


def run_events(events, start="started", max_retries=3):
    state, path, visits = start, [start], {}
    for i, event in enumerate(events):
        step = next_state(state, event)
        if not step["ok"]:
            return {"ok": False, "final": state, "path": path, "error": step["error"], "failed_at": i}
        state = step["state"]
        visits[state] = visits.get(state, 0) + 1
        if state in ("document_capture", "selfie") and visits[state] > max_retries + 1:
            state = "manual_review"
        path.append(state)
    return {"ok": True, "final": state, "path": path, "error": None, "terminal": not TRANSITIONS[state]}
