# Candidate Research Questions

## 1. How many of the 43 dropped indicators can be rebuilt from the NFHS-6 microdata?

**Who cares**:

Researchers, NITI Aayog (for the MPI and SDG index), NGOs that need endlines.

**Why it matters**:

The ministry notes that the fact sheets represent only an initial release. If the original questions were asked, the "lost" indicators are simply unpublished, not missing. As haemoglobin testing was not conducted, anaemia cannot be reconstructed, but sanitation or cooking fuel may be.

**Data needed**:

NFHS-5 and NFHS-6 questionnaires (household, woman's, man's, biomarker; on nfhsiips.in); `data/processed/indicator_comparison.csv`.

**Feasibility:** 

High. The questionnaires are public, and the comparison is mostly careful reading.

## 2. How far does the CRS "registered sex ratio at birth" differ from the NFHS-5 figure in Kerala and Bihar districts, and is the difference larger in hospital hub districts like Patna?

**Who cares:** 

State health departments, officials enforcing the law against sex-selective practices, researchers.

**Why it matters:** 

NFHS-6 dropped sex ratio at birth; CRS is now the only district-level source, but it records births by place of occurrence. If hub districts look very different, CRS cannot simply replace NFHS.

**Data needed:** 

CRS 2024 Table 6 (district births by sex); NFHS-5 Kerala and Bihar district sheets (already in `data/raw/`).

**Feasibility:** 

High. Both sources are already present.

## 3. For indicators that both NFHS and HMIS measure, how close are HMIS district figures to NFHS-5, and could HMIS stand in where NFHS no longer reports?

**Who cares:** 

District Collectors and health officials, State NHM, the Union Ministry.

**Why it matters:** 

The ministry says other official systems cover the missing indicators. Comparing the two where both exist (e.g. institutional births, immunisation) tests how far HMIS can be trusted for the indicators where it is now the only district source.

**Data needed:** 

HMIS district data (data.gov.in / HMIS portal) for 2019–21; NFHS-5 district fact sheets.

**Feasibility:** 

Medium. HMIS data is public but large and requires cleaning; need to be careful with its denominators.

## 4. In Kerala and Bihar districts declared ODF under SBM-G, what share of the population had improved sanitation according to NFHS-5?

**Who cares:**

Department of Drinking Water & Sanitation, District Collectors, journalists, researchers.

**Why it matters:**

NFHS-6 dropped sanitation, leaving SBM-G declarations as the main district source. If NFHS-5 showed many households without improved sanitation in districts already declared ODF, declared status cannot stand in for household use.

**Data needed:**

SBM-G village ODF status by district (sbm.gov.in reports); NFHS-5 district sanitation indicator (#9) from the Kerala and Bihar compendiums.

**Feasibility:**

Medium. NFHS-5 figures are available; SBM-G village reports need to be downloaded and summed by district, and timing must be matched.

## 5. How would India's Multidimensional Poverty Index and SDG Index scores change if the inputs dropped from the NFHS-6 fact sheet had to be removed or replaced with administrative data?

**Who cares:**

NITI Aayog, state planning departments, researchers who track poverty.

**Why it matters:**

At least 7 SDG Index indicators and several MPI inputs (child mortality, sanitation, cooking fuel) come from NFHS. If the next editions lose or swap these, scores may shift for reasons unrelated to real change and comparisons over time break.

**Data needed:**

SDG India Index 2023-24 indicator annex (`data/raw/`); NITI's MPI methodology report; NFHS-5 state values.

**Feasibility:**

Low to medium. Re-running the MPI properly needs microdata. A simpler version can show which goals and states rely most on dropped indicators.

## 6. In the four study districts, which kept indicators changed most between NFHS-5 and NFHS-6, and are those changes larger than the likely margin of error?

**Who cares:**

District officials, NGOs and CSR funders, journalists reporting district "progress".

**Why it matters:**

District estimates have wide margins of error. Small changes between rounds may not be real, yet they drive rankings and headlines. Knowing which changes are meaningful prevents incorrect or misleading conclusions.

**Data needed:**

NFHS-6 district compendiums for Kerala and Bihar, which show NFHS-6 and NFHS-5 values side by side (`data/raw/`); NFHS-5 state reports for sample sizes and standard errors.

**Feasibility:**

High for the comparison; medium for the margin-of-error part, since fact sheets do not publish confidence intervals.

## 7. In Kerala and Bihar districts, how does the number of LPG connections issued under PMUY compare with the share of households using clean cooking fuel in NFHS-5?

**Who cares:**

Ministry of Petroleum and Natural Gas, researchers in energy and health, journalists (the critics in `sources.md` row 10).

**Why it matters:**

NFHS-6 dropped clean cooking fuel, leaving connection counts as the main district figure. A connection is not the same as use: households may go back to firewood when refills are expensive. If NFHS-5 showed much lower use than connections suggest, connection data overstates progress.

**Data needed:**

PMUY connection data by district (pmuy.gov.in); NFHS-5 district indicator #10 from the Kerala and Bihar compendiums.

**Feasibility:**

Medium. NFHS-5 figures are available; PMUY district data needs to be found and matched to the same period.

## 8. Were the indicators dropped from NFHS-6 the ones that showed the widest gaps between states, such as Kerala and Bihar?

**Who cares:**

Researchers on health inequality, critics who argue the cuts hide inequality (`sources.md` row 12), the ministry, which says they were chosen on technical grounds.

**Why it matters:**

This tests a central claim in the debate. If dropped indicators showed larger Kerala–Bihar gaps in NFHS-5 than kept ones, the cuts reduce visibility of inequality, whatever the intent. If not, that claim is weakened.

**Data needed:**

NFHS-5 values for Kerala and Bihar for all 131 indicators (state sheets in the compendiums in `data/raw/`); `data/processed/indicator_comparison.csv`.

**Feasibility:**

High. `extract_indicators.py` can be extended to capture values as well as names, then compare gaps for kept and dropped indicators.

## 9. How do Kerala and Bihar's health plans use NFHS indicators, and how many of those indicators were dropped in NFHS-6?

**Who cares:**

State NHM, district health officials, the Union Ministry, organisations like ISDM that support district planning.

**Why it matters:**

It shows the practical cost of the cuts: not just which indicators disappeared, but which ones were actually being used to set targets and allocate money.

**Data needed:**

State Programme Implementation Plans and Records of Proceedings (published on the NHM website); `data/processed/indicator_comparison.csv`; an (optional) interview with a district or state health official.

**Feasibility:**

Medium. The documents are public but long; the analysis is a careful count of NFHS indicators cited.

## Priority Picks

**Question 8**:

Tests the central claim in the NFHS-6 debate using readily-available data.

**Question 2**:

Quickest to answer and shows whether CRS can replace NFHS at district level.

**Question 1**:

Has the widest impact: if the dropped indicators can be rebuilt from the microdata, much of the "loss" is simply temporary.