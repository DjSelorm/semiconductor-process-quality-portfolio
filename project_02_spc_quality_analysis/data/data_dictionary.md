# Data dictionary · synthetic SPC example

**Provenance:** This deterministic example dataset was manually constructed for the portfolio. It is fully synthetic and does not represent any actual wafer, process, fab, supplier, or customer. Values are illustrative only.

| Field | Type / unit | Meaning |
|---|---|---|
| `run_order` | integer | Chronological observation index, 1–60 |
| `subgroup` | string | Sequential simulated lot/subgroup identifier; 12 groups |
| `wafer_in_subgroup` | integer | Within-subgroup index, 1–5 |
| `thickness_nm` | float, nm | Illustrative post-process film thickness response |
| `defect_category` | category | Simulated assigned observation label: none, nonuniformity, residue, particle |

Subgroups are assumed to be rationally sampled five consecutive/closely related wafers. That assumption is for charting practice only. The dataset includes a visibly shifted late segment to demonstrate why signal review matters; the change is not tied to a measured physical cause. There are no specifications, calibrated measurement-system studies, or independent process metadata, so capability indices and causal claims are intentionally omitted.
