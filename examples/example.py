import pathlib
import sys

# lets `python examples/example.py` run from a fresh clone, no install needed
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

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
