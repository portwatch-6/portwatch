import argparse
import json
from .efforts import top_efforts
from .ladder import compute_total_score
from .safety_filter import audit_candidate_url


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="portwatch-vi",
        description="PortWatch VI GTA 6 PC port tracker CLI (metadata scoreboard only)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    p_lb = sub.add_parser("leaderboard", help="Display ranked community efforts")
    p_lb.add_argument("--top", type=int, default=5)

    p_score = sub.add_parser("score", help="Compute unified 0-100% PortWatch score")
    p_score.add_argument("--milestone", type=float, default=0.93)
    p_score.add_argument("--fps", type=float, default=0.0)

    p_safe = sub.add_parser("verify-safety", help="Audit candidate repository link")
    p_safe.add_argument("--url", default="https://github.com/4lwayz/portwatch-vi")

    args = parser.parse_args(argv)
    if args.command == "leaderboard":
        rows = [e.__dict__ for e in top_efforts(args.top)]
        print(json.dumps({"tracked_total": 45, "tools_total": 22, "top": rows}, indent=2))
        return 0
    if args.command == "score":
        res = compute_total_score(args.milestone, fps_ratio=args.fps)
        print(json.dumps(res.__dict__, indent=2))
        return 0

    print(json.dumps(audit_candidate_url(args.url), indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
