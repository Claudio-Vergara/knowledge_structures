# ENERGY 2040 → Lyra PRFAQ: supporting evidence

Source: Divan & Sharma, *ENERGY 2040: Aligning Innovation, Economics and Decarbonization* (Springer, 2024), written c. 2021–2023.
Companion to `energy-2040.json` / `energy-2040-graph.html`. References are book chapter and approximate position in the chapter (%), for finding the passage. Quotes are short excerpts; check them against the book before publishing.

## How the book's timeline lines up with the PRFAQ

| PRFAQ claim (2033) | What the book says (2023) | Fit |
|---|---|---|
| Lyra founded 2026 on the bet that the interface must become active | Autonomous, collaborative grid power-electronics devices "exist only in labs"; "no such autonomous devices are commercially available today" (Ch. 8, ~39%) | Strong: Lyra is the first to commercialise what the authors describe as missing |
| Lyra Interface is grid-forming by default | Grid forming at scale "possibly 10+ years from deployment" (≈2033+); millions of non-compliant inverters deployed meanwhile (Ch. 5, ~63%) | Strong, and dates Lyra's lead; frame it as Lyra beating the authors' expected timeline |
| Paralleling an existing transformer instead of waiting years for a replacement | Large power transformers take 12–36 months to build (Ch. 4, ~63%); EV charging cuts distribution-transformer life from 30+ to <3 years, and utilities don't monitor them (Ch. 4, ~52%) | Good. The book gives no distribution-transformer shortage figures; add an outside source |
| Utility-class 34.5/66 kV product in substations | Authors prescribe retrofitting "large power transformers with fractionally rated inverters and energy storage" for voltage and inertia support, "standard features within the next few years" (Ch. 8, ~62%); "augment the existing grid infrastructure with new dynamic grid control devices" (Ch. 9, ~42%) | Very strong: this is the authors' own prescription |
| Pulse: fleet-level distributed stabilizer | Controlling millions of fast distributed devices is "a major challenge … that still has to be solved"; centralized dispatch would be "unwieldy, unreliable, very expensive" (Ch. 4, ~71%); grid-forming coordination without communications "still a work in progress" (Ch. 4, ~73%) | Strong |
| C&I first, utilities later | Utility pilots took 5–10 years ("death by pilot"); grid VC fell from $25B (2006) to $0.5B (2012); utilities buy from big-balance-sheet vendors, which "automatically excluded all startups" (Ch. 8, ~50–53%). An EV maker on utilities: "We go around it!" (Ch. 8, ~54%) | Strong rationale for the go-to-market order |
| Feeder decoupling / bridging two feeders; data centers | Data centers and logistics hubs are building captive generation because grid access is too slow (Ch. 6, ~47%); 800+ GW of edge generation in 10–20 years if T&D can't expand (Ch. 6, ~49%) | Good |
| Ancillary services, dynamic capacity allocation | Most states bar behind-the-meter resources from grid services (Ch. 5, ~66%); authors want multi-owner microgrids and grid-service revenue (Ch. 8, ~68%); utility revenue should shift to balancing and stability services (Ch. 8, ~70%) | Good, but it depends on regulation. The PRFAQ should say which rule changes it assumes |
| Inverter-based resources destabilize the grid (2026 framing becomes consensus) | 2018 IEEE PES: inverter designers said they did not "have a clue"; 2021 NASEM: the grid is getting harder to control while ~100 GW/yr of inverters is added (Ch. 4, ~80%); Germany 2008 near-blackout and 315,000 inverters retrofitted (Ch. 4, ~70%) | Strong, citable precedent |
| 30% capex saving vs the legacy stack | Not addressed. The book's cost arguments are for transmission: a 345 kV line costs $2–2.5M/mile and takes 10–20 years (Ch. 5, ~51%) | Needs its own source |

## Numbers worth citing

- **Power electronics learning curve:** switches went from $10/kW (late 1980s) to $0.50/kW (2000) (Ch. 2, ~93%). Converters cost ~$1500/kW in the 1990s and have fallen more than 20× since; they are now under 10% of wind-turbine cost (Ch. 4, ~19%). Yet grid use of power electronics stayed in custom, low-volume HVDC/FACTS, which "did not ride the same learning curves" (Ch. 2, ~93%).
- **Balance of system:** transformers, substations and grid connection are "not following a steep learning curve, and where more innovation is needed" (Ch. 4, ~31%). This is the most direct line for Lyra.
- **Interconnection:** queues exceed 2000 GW with 4+ year waits, and PJM paused new PV applications for 2 years (Ch. 5, ~46%). FERC Order 2023 directs a preference for non-traditional, cheaper, faster solutions (Epilogue, ~69%).
- **Transmission:** grows ~1000 miles/yr on a 240k-mile base (0.25%/yr), against a 57% expansion needed by 2035 (Ch. 5, ~49%). Only $2.5B of the 2021 infrastructure bill went to transmission, versus $360B needed (Ch. 5, ~54%).
- **Load:**
  - ~10,000 edge data centers ≈ 100 GW of peak (Ch. 4, ~46%).
  - An e-truck depot needs 50–75 MW, a new substation and 10+ years (Ch. 4, ~58%).
  - Coincident EV charging could add up to 1000 GW of peak by 2040 (Ch. 4, ~56%).
  - The White House target is 2000 GW of clean energy by 2035, 2× today's US capacity (Epilogue, ~39%).
- **Grid edge:** customer PV grew from 1 GW (2010) to 32 GW (2020), with 320 GW projected by 2050. Some feeders exceed 100% penetration, causing reverse flows (Ch. 4, ~60%; Ch. 5, ~59%). By 2035, EVs will hold 9000 GWh of storage and 25,000 GW of inverter capacity (Ch. 8, ~15%; Ch. 9, ~69%).
- **Utility inertia:** R&D is under 0.1% of revenue, against ~10% in tech (Ch. 4, ~85%). There is $3T sunk in the centralized grid (Ch. 7, ~66%). Utilities "do not do active research or maintain skills to drive the transition to a new power electronics-rich system" (Ch. 6, ~73%).
- **Capital:** BIL + IRA + CHIPS commit more than $555B; $500B of VC and $3.2T of PE are committed (Epilogue, ~14%; Ch. 9, ~31%). DOE FOAs carry 50–80% cost share, and Loan Programs Office loans run $100M–$1B (Epilogue, ~36%).
- **Speed precedent:** Tesla's 100 MW South Australia battery took 16 weeks, "unprecedented … in the utility sector" (Ch. 4, ~43%).

## The authors' prescriptions that match Lyra's thesis

- "Modular and distributed solutions" that are "interoperable with previous generations" are "a critical requirement" (Ch. 4, ~93%).
- "Augment the existing grid infrastructure with new dynamic grid control devices … in front of and behind the meter", acting autonomously under "light supervision" (Ch. 9, ~42%).
- The grid should be built from "flexible plug-and-play components that are modular, scalable, and can interoperate across technology generations and vendors"; the authors say this is "possible today" (Ch. 9, ~81%).
- First goal: "maximize utilization of existing assets" (Ch. 8, ~60%). This matches Lyra's paralleling use case directly.
- Premium reliability for C&I customers should come from behind-the-meter assets or a utility premium service (Ch. 9, ~78%).
- Interoperability conditions: inverter-based resources "must support grid needs and be interoperable" to receive government funds (Ch. 8, ~91%).

## Risks the book raises that the PRFAQ's internal FAQ should answer

- **Death by pilot.** How did Lyra get through utility pilots faster? The PRFAQ's answer, C&I field hours first and then procurement, matches the book's diagnosis. Say it explicitly.
- **Standards lag 6–10 years** (Ch. 4, ~69%; Ch. 8, ~37%). Which grid codes allowed a grid-forming interface at C&I sites by ~2029?
- **Regulatory barriers to behind-the-meter grid services.** Pulse and ancillary services assume these were lifted. Name the assumed rule changes.
- **Cyber risk of fleet control** (Ch. 5, ~64%). Pulse needs a security story; customer-hosted deployment is part of it.
- **Death spiral and defection scenario** (Ch. 4, ~86%; Ch. 8, ~71%). Lyra could be positioned as the alternative that keeps sites on the grid while still delivering self-generation.

## Gaps: the book does not cover

Distribution-transformer shortages and lead times (only large power transformers, 12–36 months), solid-state transformers by name, capacitor banks and harmonic filters, interconnection costs at C&I scale, and AI data-center load figures (only edge data centers, qualitatively). These need other sources.
