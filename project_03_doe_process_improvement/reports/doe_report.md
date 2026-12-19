# Technical report · Simulated etch-factorial DOE

## Objective and design

This teaching case studies three two-level factors—RF power (400/600 W), pressure (20/40 mTorr), and gas flow (80/120 sccm)—in a full 2³ factorial with three replicate rows per treatment combination (24 observations). Responses are simulated etch rate, selectivity, and nonuniformity. See the [data dictionary](../data/data_dictionary.md) for units and explicit provenance.

The exercise models response as all three coded main effects plus all three two-factor interactions. The script prints ordinary least-squares summaries and Type II ANOVA tables. Run `python project_03_doe_process_improvement/scripts/analyze_doe.py` for coefficients, p-values, R², cell means, and interaction plots. Interpret effect sizes and uncertainty alongside p-values; residual independence, constant variance, and approximate normality require diagnostics. Replicate variation here was deliberately constructed, not sampled from a process.

## Simulated response trade-off and screening recommendation

The synthetic values encode faster etch at high RF power, with selectivity and uniformity trade-offs. Under the report-only screening constraints (rate ≥95 nm/min, selectivity ≥4.0, nonuniformity ≤5.5%), the high-power/low-pressure/low-flow setting has high rate but fails the selectivity and uniformity thresholds. The high-power/high-pressure/low-flow combination is constructed to meet all three thresholds while retaining a higher rate than the low-power combinations. The **screening candidate** is therefore 600 W, 40 mTorr, 80 sccm, subject to confirmation of its replicate means and uncertainty in the generated report/script output.

This is not a validated optimum or process window. The “constraints” are invented for the example; settings are fictional; no physical plasma behavior is inferred. A full continuous process window cannot be determined from two levels and no center points. The report candidate is a discrete tested treatment combination only.

## Improvement and root-cause plan

Before recommending operational adoption in a real setting: confirm tool and material constraints, measurement-system suitability, randomization and blocking by chamber/lot if needed; verify model residuals and repeatability; add center points to assess curvature; conduct confirmation runs at the candidate and nearby safe/approved settings; and review downstream electrical/yield impacts. Use a fault tree / fishbone and stratified data to investigate unexplained response changes rather than assigning a mechanism from synthetic coefficients.

## Simple FMEA (illustrative)

| Failure mode | Potential effect | Example cause category to investigate | S | O | D | RPN | Example control/action |
|---|---|---|---:|---:|---:|---:|---|
| Etch rate below target | Residual film / throughput loss | Delivery, chamber condition, recipe control | 6 | 4 | 4 | 96 | Monitor rate with qualified metrology; verify endpoint and maintenance state |
| Selectivity too low | Underlayer loss or profile damage | Chemistry balance, bias, loading | 8 | 3 | 5 | 120 | Use monitor structures and cross-section checks; set validated guard bands |
| Across-wafer nonuniformity high | CD/profile and electrical variation | Flow distribution, temperature, chamber hardware | 7 | 4 | 5 | 140 | Map multiple sites; trend spatial signatures; verify hardware/process repeatability |
| DOE conclusion not reproducible | Invalid process change | Confounding, measurement error, unmodeled curvature | 8 | 3 | 7 | 168 | Randomize/block, assess residuals, add center/confirmation runs |

S/O/D are illustrative 1–10 rankings and RPN is their product, used only to demonstrate prioritization. They are not based on a company's FMEA scale or risk acceptance policy. A high RPN is not a substitute for severity-based escalation.

## Conclusion and limitations

The scripted factorial exposes how multiple responses can conflict and why interaction terms and constraints matter. It cannot provide causal manufacturing evidence, physical process limits, or a release recommendation. Use validated recipes, actual measurement data, domain review, safety approval, and a pre-approved confirmation/control plan for real improvement work.