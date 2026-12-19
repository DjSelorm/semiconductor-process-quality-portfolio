# Data dictionary · synthetic etch DOE

**Provenance:** All 24 rows were simulated/constructed for this portfolio. No etch tool or wafer was operated. The encoded response pattern was chosen to illustrate main effects, interactions, replicate variation, and a constrained trade-off; it is not a physical or literature-derived response surface.

| Field | Type / unit | Description |
|---|---|---|
| `run_order` | integer | Run order in this teaching dataset; each factor combination has three replicates |
| `replicate` | integer | Replicate index, 1–3 |
| `rf_power_W` | W | Simulated low/high RF power settings: 400 / 600 |
| `pressure_mTorr` | mTorr | Simulated low/high pressure: 20 / 40 |
| `gas_flow_sccm` | sccm | Simulated low/high flow: 80 / 120 |
| `etch_rate_nm_min` | nm/min | Synthetic response; larger is faster |
| `selectivity_ratio` | dimensionless | Synthetic response; larger is more selective |
| `nonuniformity_pct` | % | Synthetic across-wafer nonuniformity; smaller is preferred |

Illustrative screening constraints used only in the report: etch rate ≥ 95 nm/min, selectivity ≥ 4.0, nonuniformity ≤ 5.5%. These are invented teaching thresholds, not product specifications or safe/qualified process limits. Factor settings are fictitious study levels and are not operating instructions.
