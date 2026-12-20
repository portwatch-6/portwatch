# portwatch-gta-6

Open-source **PortWatch VI** (`4lwayz/portwatch-vi`) companion scoreboard and Python scout utility answering *"Does GTA VI run on PC yet?"*. Tracks **45 community porting, static recompilation, and Vulkan/DX12 compatibility projects** alongside **22 asset utilities** on one unified **0–100% milestone ladder** refreshed every 3 hours via GitHub Actions. *Informational tracker only — zero proprietary game files, keys, or binaries are hosted or linked.*

<p align="center">
<img width="479" height="640" alt="image" src="https://github.com/user-attachments/assets/cb77db23-53c5-46ea-a3e0-5b63a410602e" />

<img width="739" height="415" alt="image" src="https://github.com/user-attachments/assets/82def8b3-bb17-478d-9b18-31567476c565" />

## Unified 0-100% GTA VI Milestone Ladder
- **Two-phase scoring model**: assigns `0–30%` across boot groundwork milestones (analysis, loader stubs, Vulkan/DX12 init, world render) and `30–100%` across live frame rate, visual fidelity, and memory stability inside [`ladder.py`](files/portwatch_vi/ladder.py).
- **Effort registry**: tracks community projects (`Kelvaroq`, `VIctory-NVIDIA`, `DexNom`, `Uilian`, `ZETTROX`) with GPU target metadata inside [`efforts.py`](files/portwatch_vi/efforts.py).

<p align="center">
<img width="1200" height="630" alt="image" src="https://github.com/user-attachments/assets/e3d178b7-8569-4b7e-a4d9-10f48cb4971f" />


## Automated 3-Hour Scout and Fake-Build Filtering
1. Separates verified commit/frame-capture evidence from spam clones and flagged fake mirrors using [`safety_filter.py`](files/portwatch_vi/safety_filter.py).
2. Run the local leaderboard CLI: `python -m portwatch_vi.cli leaderboard --top 5`.

<img width="310" height="163" alt="image" src="https://github.com/user-attachments/assets/cbb0636c-fbcc-469c-8d59-275da9bd8480" />
