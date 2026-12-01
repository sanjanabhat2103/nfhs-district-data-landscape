# District Health Data In India

## 1. Why district data matters

India is a vast country with more than 700 districts. Health services are planned and delivered district by district: each district manages its own hospitals, primary health centres and outreach and makes its own plans and spending decisions.

National and state averages can conceal big differences. Two districts in the same state can be very far apart. For instance, even within Kerala, widely considered to be the best state in India in terms of health, 28% of young children in Wayanad are stunted, as against 12% in Thiruvananthapuram, a gap that a single state figure would hide.

Many people make decisions using district data. District Collectors decide which blocks and programmes receive attention and funding. District Health Officials draft the annual District Health Action Plan. The State Health Department utilises district-level data to work out how to split the budget across districts. NGOs and CSR funders look at which districts to work in.

This brief explains where district health data comes from, why NFHS holds a special place among those sources, and what the changes in NFHS-6 mean for the people who use it.

## 2. How district health data is produced

District health data in India comes from four kinds of sources, each of which collects data differently.

- **Sample-based Sources (NFHS, SRS)**: Data is collected from a representative sample of households.
- **Administrative Data (HMIS, SBM-G, Mission Antyodaya)**: Data created while running government programmes.
- **Registration (CRS)**: Legally required recording of every birth and death.
- **Composites and Aggregators (SDG Index, ISDM DataShakti)**: Reuse data from other sources.

Each one trades off frequency, coverage and independence in different ways.

- **HMIS** is monthly and goes down to sub-district level, but only counts people who make use of public facilities. It has no reliable denominator.
- **CRS** covers every registered birth and death, but records them by place of occurrence and gives district counts (not rates).
- **SRS** gives reliable mortality rates, but only down to state level (or groups of districts).
- **SBM-G** reports village sanitation status, but much of it is self-declared and unverified.

Thus, no single source is frequent, independent, district-level and comparable over time all at once. They each only paint a part of the picture.

## 3. What makes NFHS different

The following things together make the NFHS unique.

- **Household-based**: It reaches people who never visit a facility and captures care from the private sector.
- **Independent**: It is run by IIPS, separate from the programmes it measures and can check what administrative systems report.
- **District-level**: Representative for 700+ districts. NFHS-6 covered 715 districts and about 6.79 lakh households.
- **Comparable over time**: Rounds since NFHS-1 (1992-93) use consistent definitions for core indicators, making it possible to track trends.

Biomarkers (height, weight, blood pressure, blood sugar, and in NFHS-5 haemoglobin) capture conditions people may not know they have. These are measured rather than asked.

By sampling households, it counts its own denominators, unlike HMIS, which has to estimate them.

The SDG India Index uses NFHS-5 for at least 7 indicators, and the Multidimensional Poverty Index is built from NFHS. Many other measures rest on this one survey.

Its limitations are that it runs only every three to five years, and district estimates carry wide margins of error.

## 4. What changed in NFHS-6

The state fact sheets were released on 29 May 2026, and district compendiums on 20-21 August 2026. Both are marked provisional. Fieldwork ran from May 2023 to December 2024 across 715 districts, covering every state and union territory except Manipur.

The number of indicators changed from 131 in NFHS-5 to 101 in NFHS-6, with 88 retained, 43 dropped and 13 added. It is the first round in which the list of indicators shrank; earlier rounds kept old indicators and added new ones.

![NFHS-5 vs NFHS-6 indicators by area](../figures/indicator_changes_by_theme.png)

- **Whole areas were removed**: anaemia (all 7 indicators), cancer screening (4), HIV / AIDS knowledge (4), child mortality (3) and family planning service quality (2).
- **Key household indicators** were also removed, such as sanitation, clean cooking fuel, birth and death registration, and sex ratio at birth.
- **Some areas were untouched**: blood sugar, hypertension, tobacco and alcohol, and gender-based violence.

Most of the 13 additions are variations on existing measures (any vaccine, any antenatal visit, unmet need for limiting), along with new population measures such as the share aged 60 and above.

Haemoglobin was not tested in NFHS-6, so these anaemia indicators cannot be rebuilt later from the microdata.

Among the 43 dropped indicators, 23 have no current district-level data from any source this analysis could identify, and the other 20 have only administrative proxies that measure something different. None of them has an equivalent, independent district-level replacement.

## 5. The arguments on each side

**The ministry's case**:

In a reply to the Rajya Sabha, the Ministry of Health stated that the NFHS-6 indicators were chosen on the advice of a Technical Advisory Committee, in line with the government's data harmonisation initiative, and limited to key health indicators. It also said that these fact sheets were only a first release and that the missing indicators will appear subsequently in later outputs, or are already covered by other official systems.

The ministry has further said the fact sheets avoid duplicating other surveys. The underlying argument is one of efficiency: a more focused survey costs less and asks less of respondents.

**The critics' case**:

Critics argue that the main strength of NFHS is its comparability over time, and that breaking the series for 43 indicators loses this (DT Next). Writers in The Wire point out that dropping clean cooking fuel and sanitation removes the independent check on two flagship schemes. Others dispute that harmonisation justifies the cuts, since the replacement sources measure different things (Telangana Today), and warn that losing equity indicators makes marginalised groups less visible. The South First has asked whether dropping anaemia, cancer screening and HIV indicators amounts to suppressing uncomfortable data.

**What this analysis adds**:

The coverage map here tests the claim that other systems fill the gap. 

For most dropped indicators, the alternatives are available only at state level (SRS), as counts rather than rates (CRS), or as administrative proxies produced by the same programmes they would be assessing (HMIS, SBM-G).

At the same time, some indicators may return in the full report or the microdata, so the extent of the loss cannot be judged until those are released.

## 6. What remains unresolved

The full cost of the NFHS-6 changes is not yet clear. It depends first on what the full report and the microdata contain: if the underlying questions were still asked, some of the 43 dropped indicators can be rebuilt, though anaemia cannot. It also depends on whether other sources can stand in at district level, which can be tested by comparing CRS and HMIS district figures with NFHS-5 where both exist. A third open question is whether the cuts fell hardest on the indicators that showed the widest gaps between places, as critics suggest.

District figures also need careful reading. In Patna, for example, child stunting appears to have risen from 34.5% to 42.7% between rounds, but without confidence intervals it is hard to say how much of that change is real.

These questions are set out in `research_questions.md`. Until they are answered, district planners will be working with less independent information than they had five years ago.

## Key Sources

- IIPS / MoHFW: NFHS-6 India, state and district fact sheets (2026); NFHS-5 fact sheets (2020–21)
- ORGI: Civil Registration System Report 2024; SRS Statistical Report 2024
- NITI Aayog: SDG India Index 2023-24
- Ministry statements: Business Standard (4 Aug 2026), India Today NE and News On AIR (7 Jun 2026)
- Critics: The South First, The Wire, Telangana Today, DT Next (May–Sep 2026)
- `data/processed/` and `docs/` in this repository

Full list with links: `sources.md`.