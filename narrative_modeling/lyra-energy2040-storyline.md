# Lyra against the ENERGY 2040 backdrop

Companion to `lyra-energy2040.json` / `lyra-energy2040-graph.html`. The graph's **Story** mode follows the order of this text. **Causal** mode shows the inferred chronology. Orange events are on the Lyra track. Dashed events are projections that have not happened: the ENERGY 2040 authors' forecasts (made in 2023) and Lyra's own outlook (made on IPO day, 2033).

Sources: Divan & Sharma, *ENERGY 2040* (2024), via `energy-2040.json` and `energy-2040-lyra-notes.md`. Lyra PRFAQ v4 (IPO day, October 2033). Dual-feed screening, `C:\code\explorer\results` (7 Dec 2026).

Confidential: builds on the internal PRFAQ.

---

## The storyline

**Twenty years of disruption at the edge (1990–2022).** Power electronics became cheap: switch cost fell more than 20× from the late 1980s, yet the grid kept it to custom HVDC and FACTS projects. Wind and solar became cheaper than coal and gas. Rooftop PV and storage began pushing power backwards up distribution feeders. EVs went mainstream, and streaming, AI and edge data centers added new load. As inverters displaced spinning machines, the grid lost inertia and fault current. In 2008 Germany came close to a blackout when rooftop inverters tripped together, and standards for inverter behaviour have trailed the technology by 6–10 years. Utilities tested new grid technology for five to ten years before buying, and the startups that built it died of "death by pilot".

**A grid that cannot be built fast enough.** US transmission grows about 0.25% a year. Interconnection queues passed 2000 GW and four-year waits. Data centers and logistics hubs started building their own generation instead of waiting. By 2021, IEEE and NASEM panels conceded that the grid was getting harder to control. Extreme-weather outages made resilience a board-level concern.

**The warning (2023).** Divan and Sharma reported that autonomous, collaborative grid power-electronics devices existed only in labs. They forecast four things:
- *Grid-edge stress*: EV charging would overheat distribution transformers, e-truck depots would need new substations, and the grid edge would become the most stressed part of the system.
- *The next 20 years*: grid forming at scale was more than ten years away, and transmission would miss the expansion needed.
- *2040 scenarios*: more than 800 GW of generation would be built at the edge because the network could not deliver it, and self-generation could tip utilities into a defection "death spiral".
- *A chaotic transition*: the grid would fail in extreme-weather corner cases.

Their prescription was to augment the grid that already exists. That meant maximizing utilization of existing assets and retrofitting transformers with fractionally rated converters. They put a FREE 2040, a clean, resilient grid ecosystem, within reach if the transition is managed. Policy started to move: FERC Order 2023 and more than $555B of federal funding.

**The founders read the contingency (2026).** Lyra's founders drew one conclusion from this. The transition would be decided at the grid edge, and no commercial device there could act: none was grid-forming, autonomous or interoperable. They founded Lyra in 2026 on the bet that the interconnection itself must become an active device. Their first study, a dual-feed screening completed in December 2026, tested 266,541 large non-residential parcels in six states:
- 25,400 were candidates for being served by more than one feeder.
- In the utility territories that publish hosting capacity, 10,945 sites have at least two nearby feeders with spare capacity. The median second-best feeder offers 2.01 MW, and 7,628 sites have two feeders with at least 1 MW each.

Distribution capacity is already in the ground next to these sites, but sits idle because feeders cannot share it. Lyra therefore chose its launch applications on purpose. *Feeder bridging* draws power from two feeders without coupling them. *Transformer paralleling* adds capacity next to a full transformer. The Interface was designed grid-forming by default and interoperable from day one.

**Going around the pilot (2027–2029).** Lyra avoided utility pilots by selling first to customers behind the meter. The customer owns the device, and the utility sees a better-behaved interconnection, not a new technology to approve. First deployments came in 2028. In 2029 a California water district doubled its pumping capacity without a utility upgrade by paralleling its transformer. The first bridged fleet depots charged e-trucks from two existing feeders instead of waiting a decade for a substation.

**From the edge into the substation (2029–2031).** Field hours were the utilities' evidence. In 2029 Lyra released the LX 34.5 kV product, a fractionally rated converter installed alongside existing substation transformers. This is the retrofit the authors had prescribed. In 2030 the Interface was grid-forming at scale, three or more years ahead of the authors' forecast. The same year brought Lyra OS, which keeps self-generating sites on the grid as contributors, and Lyra Pulse, which coordinates the fleet as a distributed stabilizer. In 2031 the 66 kV LX began sharing capacity between substations, applying feeder bridging one level up.

**Scale and listing (2032–2033).** By 2032 Lyra had 1,800+ sites and 2.4 GW under management. 40% of shipments solved problems that had no off-the-shelf answer, and utilities provided 18% of revenue. Utilities require publicly reporting suppliers for substation equipment, so Lyra listed in October 2033. Its IPO-day outlook: by 2035, bridged feeders and substations run distribution as a shared, meshed network that defers new substations; by 2040, edge resources act as one coordinated stabilizing asset.

**The altered trajectory.** In the graph, Lyra's milestones *cause* the authors' prescribed outcome: the converter retrofits arrive. They *prevent* (in practice: mitigate) several of the authors' negative forecasts:
- the grid-forming delay
- depots waiting on substations
- overheated transformers
- corner-case failures
- the defection spiral

They also *enable* the FREE 2040 ecosystem. None of this is claimed to be certain. These links are the PRFAQ's thesis, set against the authors' warning.

---

## Changes to the Lyra PRFAQ (v4 → proposed)

| # | Topic | PRFAQ v4 | Proposed | Why (ENERGY 2040 / screening) |
|---|---|---|---|---|
| 1 | Founding story | "Built on a bet that the interface … had to become active" | Founders explicitly respond to a named contingency: grid-edge stress, grid forming 10+ years away, devices "only in labs" | Book Ch. 4–5, Ch. 8 ~39%: turns a bet into a reasoned response |
| 2 | Feeder bridging | Customer-discovered use ("driven by the creativity of customers") | Launch application, chosen from the Dec 2026 dual-feed screening. Framed as raising **network utilization** of stranded distribution capacity | Authors' first goal: "maximize utilization of existing assets" (Ch. 8 ~60%); transmission grows 0.25%/yr (Ch. 5 ~49%); screening: 10,945 sites with two feeders with spare capacity |
| 3 | Go-to-market | Implicit | Explicit: behind-the-meter, customer-owned first, so no utility pilot. Field hours become the utility's evidence | "Death by pilot", VC collapse, utilities exclude startups (Ch. 8 ~50–53%) |
| 4 | Grid forming | "Grid-forming and grid-cooperative by default" | Same, dated: at scale in 2030, ahead of the authors' "10+ years" (≈2033+). Add "interoperable, plug-and-play" | Ch. 5 ~63%; Ch. 9 ~81% |
| 5 | LX utility product | Device inside substations, same engine | Fractionally rated converter **alongside** existing substation transformers (augment, not replace); 66 kV shares capacity between substations | The authors' prescription almost word for word (Ch. 8 ~62%; Ch. 9 ~42%) |
| 6 | New application | — | E-truck and fleet depots powered from two existing feeders | Depots need 50–75 MW and a new substation that takes 10+ years (Ch. 4 ~58%) |
| 7 | Lyra OS | Orchestrates behind-the-meter loads and DERs | Also positioned against grid defection: self-generating sites stay connected and contribute | Death-spiral scenario (Ch. 4 ~86%; Ch. 8 ~71%) |
| 8 | Pulse | Distributed stabilizer, fleet API | Framed as the answer to the "still unsolved" problem of coordinating millions of fast devices | Ch. 4 ~71–74%, ~80% (IEEE 2018, NASEM 2021) |
| 9 | Data centers | A growth market: pilots 2028, 130 sites in 2032, "top choice" | Played down: a grid stressor in the backdrop. One line in the release (130 sites connected as well-behaved loads); no pilot milestone | Fixing the grid at large also serves them (v6) |
| 10 | Naming | "Director" appears in 3 places | Use "Lyra OS" throughout | Internal consistency |

Unchanged: founding year 2026, water-district quote (2029), 34.5 kV in 2029, 66 kV in 2031, 2032 metrics, IPO date and valuation.

## Cautions before any of this goes into the PRFAQ

- **The screening counts candidates, not confirmed dual-fed sites.** A line on or near a parcel does not mean it is connected. Hosting-capacity values are utility screening figures and **are not additive**: two feeders at 3 MW do not make 6 MW. The capacity figures cover only PG&E, SCE, SDG&E and United Illuminating. Use phrases like "screening identified", never "Lyra can unlock N GW".
- **Scale check:** 1,800 sites by 2032 is about 16% of the 10,945 screened sites with two feeders with spare capacity. It is plausible, but the fleet also covers paralleling and data-center sites.
- **Item 5 is a product decision, not just wording.** A fractionally rated converter alongside a transformer is a different device class from a full replacement. It needs your engineering view before the PRFAQ adopts it.
- **"Prevents" links in the graph mean "mitigates"**, as the PRFAQ's thesis. They are not claims that a projected problem is avoided.
- **Book quotes are short excerpts with chapter positions.** Verify them before external use.
