SUSPICIOUS_TOKENS = (
    "free-full-game",
    "cracked-iso",
    "password-archive",
    "leaked-exe-zip",
)


def audit_candidate_url(url: str) -> dict[str, object]:
    lowered = url.lower()
    hits = [tok for tok in SUSPICIOUS_TOKENS if tok in lowered]
    return {
        "url": url,
        "safe_metadata_only": len(hits) == 0,
        "flags": hits,
    }
