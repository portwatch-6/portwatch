from dataclasses import dataclass

LADDER_SHARE = 30.0
PERF_SHARE = 70.0


@dataclass(frozen=True)
class LadderScore:
    milestone_pct: float
    fps_score: float
    fidelity_score: float
    memory_score: float
    total_pct: float


def compute_total_score(
    milestone_ratio: float,
    fps_ratio: float = 0.0,
    fidelity_ratio: float = 0.0,
    memory_ratio: float = 0.0,
) -> LadderScore:
    m_pct = max(0.0, min(1.0, milestone_ratio)) * LADDER_SHARE
    perf_avg = (
        max(0.0, min(1.0, fps_ratio))
        + max(0.0, min(1.0, fidelity_ratio))
        + max(0.0, min(1.0, memory_ratio))
    ) / 3.0
    total = round(m_pct + perf_avg * PERF_SHARE, 1)
    return LadderScore(
        milestone_pct=round(m_pct, 1),
        fps_score=round(fps_ratio * 100.0, 1),
        fidelity_score=round(fidelity_ratio * 100.0, 1),
        memory_score=round(memory_ratio * 100.0, 1),
        total_pct=total,
    )
