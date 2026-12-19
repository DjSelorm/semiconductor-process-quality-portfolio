# Technical report · Baseline planar nMOS integration

## Executive summary

This case study maps a simplified bulk-silicon nMOS transistor flow from incoming wafer to wafer probe. It emphasizes that device performance is an integrated outcome: lithographic geometry, dielectric/interface quality, dopant profile, thermal history, contacts, and interconnect jointly contribute. The flow and material choices are illustrative, not a qualified recipe.

## Representative process sequence

1. **Wafer preparation:** verify substrate identity, orientation, resistivity, surface condition, and contamination; clean and prepare the surface.
2. **Isolation and active regions:** pattern isolation and form dielectric isolation; define active silicon. The selected isolation process controls parasitic conduction and consumes layout area.
3. **Well/channel engineering:** lithography and ion implantation establish body and channel dopant profiles. Implant dose/energy and later thermal budget influence threshold, junction behavior, and short-channel effects.
4. **Gate dielectric:** form a thin dielectric (thermal SiO₂ in this legacy baseline) on a controlled silicon surface. Thickness, interface-state density, and defects influence gate capacitance, leakage, and reliability.
5. **Gate conductor:** deposit polysilicon, pattern by lithography and etch. CD, profile, overlay, and residue impact effective channel length and gate integrity.
6. **Source/drain:** use the patterned gate as a self-aligned mask for source/drain implants, then anneal to activate dopants and repair damage while limiting lateral diffusion.
7. **Interlayer dielectric and contacts:** deposit dielectric, open contacts, and form a barrier/conductor stack and interconnect. Surface preparation, coverage, fill, and contamination affect contact resistance and opens/shorts.
8. **Passivation and electrical test:** protect the device, open pads, and probe monitor structures and devices. Use wafer maps and parametric distributions to feed back to process control.

See the [flow diagram](../diagrams/nmos_process_flow.mmd) and [step-by-step controls](../data/process_steps.csv).

## Process–structure–property–performance chains

- **Oxidation / dielectric formation →** thickness and Si/dielectric interface → capacitance, interface response, leakage → threshold and switching behavior. Thickness alone does not establish interface quality.
- **Lithography and gate etch →** gate CD/profile and edge condition → effective channel geometry and parasitics → drive current, leakage, and device variability.
- **Implant plus activation →** dopant concentration/depth and junction profile → sheet/junction resistance and electric field → series resistance, leakage, and short-channel behavior.
- **Contact clean, barrier and metallisation →** interface and conductor continuity → contact resistance → delay and functional yield.

These are qualitative causal chains; quantitative sensitivities are technology-specific and are not estimated from data in this project.

## Integration risks and controls

Thermal steps are coupled: the cumulative thermal budget can alter dopant profiles and interfaces. Etch must stop on or protect underlying layers without leaving residue or damaging the dielectric. Film stress and topography affect subsequent lithography and coverage. Contamination control matters across module boundaries. A practical control plan combines incoming checks, equipment/process monitors, inline metrology, defect inspection, and electrical test rather than relying on one metric. The characterization matrix gives examples.

## Conclusion and limits

The process flow demonstrates the logic of integration and highlights where material properties and unit-process variation translate to electrical outcomes. It omits many modern modules and does not prescribe setpoints, acceptance limits, or release criteria. A real flow requires a technology-specific process of record, qualified tools/materials, safety review, and statistically justified control limits.