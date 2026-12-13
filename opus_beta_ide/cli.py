import argparse
import json
from .canary_router import BetaIdeProfile, compile_session_config


def main() -> int:
    ap = argparse.ArgumentParser(description="Claude Code Beta IDE canary profiler")
    ap.add_argument("--channel", choices=["stable", "canary"], default="canary")
    ap.add_argument("--model", default="claude-opus-5-5")
    ap.add_argument("--thinking-budget", type=int, default=32768)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    cfg = compile_session_config(
        BetaIdeProfile(
            primary_model=args.model,
            channel=args.channel,
            thinking_budget_tokens=args.thinking_budget,
        )
    )
    print(json.dumps(cfg, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
