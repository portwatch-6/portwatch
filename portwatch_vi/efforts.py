from dataclasses import dataclass


@dataclass(frozen=True)
class EffortEntry:
    effort_id: str
    name: str
    approach: str
    gpu_target: str
    ladder_pct: float
    status: str


TRACKED_EFFORTS: tuple[EffortEntry, ...] = (
    EffortEntry("kelvaroq", "Kelvaroq", "Static Recompilation", "Vulkan / DX12", 28.0, "tracked"),
    EffortEntry("victory-nvidia", "VIctory-NVIDIA", "NVIDIA Vulkan Layer", "RTX / CUDA", 25.0, "tracked"),
    EffortEntry("dexnom", "DexNom", "Binary Translation", "AMD / NVIDIA", 22.0, "tracked"),
    EffortEntry("vitoriabr", "Uilian", "PC Compatibility Runtime", "DX12 / Vulkan", 19.0, "tracked"),
    EffortEntry("zettrox", "ZETTROX", "Groundwork / Boot", "x86-64 AVX2", 16.0, "tracked"),
)


def top_efforts(limit: int = 5) -> list[EffortEntry]:
    return sorted(TRACKED_EFFORTS, key=lambda e: e.ladder_pct, reverse=True)[:limit]
