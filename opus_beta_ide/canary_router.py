from dataclasses import dataclass, asdict

PRODUCTION_MODELS = (
    "claude-opus-5-5",
    "claude-fable-5-2",
    "claude-sonnet-5-5",
)


@dataclass(frozen=True)
class BetaIdeProfile:
    primary_model: str = "claude-opus-5-5"
    fallback_model: str = "claude-fable-5-2"
    channel: str = "canary"
    thinking_budget_tokens: int = 32768
    context_window_tokens: int = 1_000_000


def compile_session_config(profile: BetaIdeProfile) -> dict:
    if profile.primary_model not in PRODUCTION_MODELS:
        raise ValueError(f"Unsupported public model ID: {profile.primary_model}")
    if not (1024 <= profile.thinking_budget_tokens <= 65536):
        raise ValueError("thinking_budget_tokens must be between 1024 and 65536")

    headers = ["interleaved-thinking-2026", "ide-workspace-sync"]
    if profile.channel == "canary":
        headers.append("ide-canary-telemetry")

    return {
        "profile": asdict(profile),
        "anthropic_beta_headers": headers,
        "tool_loop_guard": {"max_auto_retries": 3, "require_verified_diff": True},
    }
