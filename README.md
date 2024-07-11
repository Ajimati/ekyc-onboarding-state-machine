# eKYC onboarding flow as a state machine

Model the identity verification journey as explicit states and events, so retries, manual review and dead ends are decided in one place.

## Usage

Needs Python 3.8 or newer and nothing else. From the repository folder:

```bash
cd ekyc-onboarding-state-machine
python -m unittest discover -s tests
```

## Usage

```python
from onboarding_fsm import run_events

result = run_events(
    ['start_capture',
     'document_captured',
     'document_ok',
     'selfie_captured',
     'liveness_fail',
     'selfie_captured',
     'liveness_pass',
     'match',
     'clear'],
)
print(result)
```

Result:

```json
{
  "ok": true,
  "final": "approved",
  "path": [
    "started",
    "document_capture",
    "document_check",
    "selfie",
    "liveness",
    "selfie",
    "liveness",
    "face_match",
    "screening",
    "approved"
  ],
  "error": null,
  "terminal": true
}
```

Or from the command line:

```bash
python -m onboarding_fsm '["start_capture","document_captured","document_ok","selfie_captured","liveness_fail","selfie_captured","liveness_pass","match","clear"]'
```

## API

- `allowed_events(state)`
- `next_state(state, event)`
- `run_events(events, start="started", max_retries=3)`

## The rules it applies

- States: started, document_capture, document_check, selfie, liveness, face_match, screening, manual_review and the three end states approved, rejected and abandoned.
- Events are the outcomes of each step, for example document_ok, liveness_fail or match_uncertain.
- Failing document or liveness checks send the person back to the capture step, and a retry budget (3 by default) turns endless loops into a manual review.
- `run_events` replays a list of events and returns the path, the final state and any invalid event, which makes it handy for tests and for simulating a journey.

## What it does not do

- This is a skeleton. Real flows add resume tokens, expiry, consent and audit logging.
- The states and events are a common shape, not a regulatory requirement. Change them to match your own policy.

## Checking it works

Run `python -m unittest discover -s tests`. The cases in `tests/cases.json` come from published examples where those exist and from hand-checked values otherwise.

## Production use

The outcomes that drive this flow (document check, liveness, face match) come from SDK calls: FaceOnLive offers ID document recognition, liveness detection and face recognition.

[FaceOnLive](https://faceonlive.com) · [GitHub](https://github.com/FaceOnLive)

## License

MIT, see [LICENSE](LICENSE).
