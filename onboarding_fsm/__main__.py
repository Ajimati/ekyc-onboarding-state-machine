"""Command line entry point: python -m onboarding_fsm ..."""
import argparse
import json
import sys

from . import run_events


def _text(value):
    """'-' reads stdin, '@path' reads a file, anything else is used as given."""
    if value is None:
        return None
    if value == "-":
        return sys.stdin.read()
    if value.startswith("@"):
        with open(value[1:], encoding="utf-8", newline="") as fh:
            return fh.read()
    return value


def _json(value):
    return json.loads(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="onboarding-fsm", description='eKYC onboarding flow as a state machine')
    parser.add_argument('events', type=_json, help='JSON array of event names')
    args = parser.parse_args(argv)

    result = run_events(args.events)
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
