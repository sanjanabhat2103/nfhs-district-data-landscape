# Glossary

The definitions of terms used are listed here. If the term is relevant to a certain file, there will be a *See:* pointer.

## Types Of Data

**Administrative Data**:

Records that are created while a government programme is run, such as facility reports, scheme registers or birth and death registrations. These are collected for non-statistical reasons. Although frequent and inexpensive to use, they only cover those individuals and events that pass through the system.

*See: HMIS, CRS, SBM-G, Mission Antyodaya in `data_ecosystem.md`.*

**Aggregator (data platform)**: 

A system that collects, standardises and unifies data from multiple disparate sources, so that different datasets can be analysed and compared in one place. Since it collects no data of its own, its accuracy and coverage depend entirely on its sources.

*See: ISDM DataShakti in `data_ecosystem.md`.*

**Biomarker**:

A measurable indicator of some biological state or condition. It is a physical measurement taken from a survey respondent, rather than an answer to a question, such as height, weight, blood pressure, blood sugar or haemoglobin. It gives objective data on health conditions that people may be unaware they have.

*See: NFHS. NFHS-6 did not test haemoglobin, so its anaemia indicators were dropped.*

**Civil Registration**:

The continuous, permanent and compulsory recording of vital events, such as births, deaths and still births as required by law. In India, this is governed by the Registration of Births and Deaths Act, 1969. It aims to cover every event but can only count what has been registered and cannot measure its own gaps.

*See: CRS in `data_ecosystem.md`; birth and death registration in `data/manual/alternative_sources.csv`.*

**Composite Index**:

A single score built by combining several separate indicators, often normalised to a common scale and averaged. Though it makes overall comparison and ranking easy, it collects no data itself and hides which indicators drive the score.

*See: NITI Aayog SDG India Index in `data_ecosystem.md`. At least 7 of its indicators come from NFHS-5.*

**Sample Survey**:

A statistical method for collecting data from and about a sample (subset) of a population to make scientifically valid inferences about the entire group. The results are estimates with a margin of error, which grows as the sample behind an estimate becomes smaller.

*See: NFHS, SRS in `data_ecosystem.md`.*

## How Surveys Work

**CAPI (Computer-Assisted Personal Interviewing)**:

A face-to-face data collection method where an interviewer uses a tablet, smartphone or laptop to administer a structured questionnaire and record responses directly into software. Automatic checks pick up missing questions and impossible figures during the interviews and the data are collected more quickly by the survey team.

*See: NFHS in `data_ecosystem.md`.*

**Dual Record System**: 

A method that records births and deaths in two independent ways: continuous recording by a local enumerator and a separate survey every six months by a supervisor. Both lists are matched and differences noted. Therefore, any event that is overlooked by one technique can be caught by the other.

*See: SRS in `data_ecosystem.md`.*

**Fact Sheet, Report and Microdata**:

The three stages in which NFHS findings are released. The first stage consists of fact sheets, which are short tables of important indicators, labelled provisional. The next stage comprises full reports at the national and state levels with detailed tables and methodologies. Finally, microdata (anonymised individual and household responses) are released for researchers to compute indicators absent from the fact sheets, provided the underlying questions were asked.

*See: NFHS-6 fact sheets (`sources.md` rows 1–2); the ministry's statement that a fuller report will follow (row 8).*

**Margin of Error / Confidence Interval**:

The interval within which the actual figure is expected to fall, since a survey only measures a sample. A 95% confidence interval means that if the survey were repeated many times, about 95 out of 100 such ranges would contain the true value. Since smaller samples yield wider intervals, small differences between rounds could be due to chance.

*See: NFHS district estimates; SRS bulletins, which publish 95% confidence limits.*

**Sampling Frame**:

The list of units, such as villages, census blocks or households from which a survey's sample is drawn. If the frame is out of date, newly built areas and shifting populations are missed. The sample may no longer represent the population well.

*See: SRS in `data_ecosystem.md`, whose sample frame is based on an old census.*

## Indicators And Measures

**Anaemia**:

A blood disorder characterised by a reduced number of healthy red blood cells or low haemoglobin levels, impairing the body's ability to carry oxygen to tissues. Surveys classify it by using haemoglobin cut-offs that vary by group: below 11.0 g/dl for children aged 6–59 months and pregnant women, below 12.0 g/dl for non-pregnant women and below 13.0 g/dl for men. The results also depend on how blood is drawn: NFHS-5 used capillary (finger-prick) blood, which can give different readings from venous blood.

*See: the 7 dropped anaemia indicators in `data/processed/indicator_comparison.csv`.*

**Denominator**:

The "out of how many" in a rate / percentage, such as the total number of eligible children when calculating vaccination coverage. Surveys count their denominator directly by interviewing a sample of households. Administrative systems count only the people they serve. Hence, they must estimate the denominator from population projections, which can push coverage figures above 100% or hide gaps.

*See: HMIS in `data_ecosystem.md`; `district_proxy` notes in `data/manual/alternative_sources.csv`.*

**Indicator**:

A single, precisely defined measure used to track a condition over time or compare places, such as the percentage of children under 5 who are stunted. Its definition (who is counted, what age range, what cut-off) must stay the same across rounds for comparisons to be valid.

*See: `data/processed/nfhs5_india_indicators.csv` and `nfhs6_india_indicators.csv`.*

**Infant, Neonatal And Under-Five Mortality Rates (IMR, NMR, U5MR)**:

The number of children who die before a given age per 1,000 live births: before 28 days for the neonatal mortality rate (NMR, written NNMR in NFHS), before age 1 for the infant mortality rate (IMR) and before age 5 for the under-five mortality rate (U5MR). These are key measures of child health and of the health system as a whole.

*See: dropped indicators #25–27 in `data/processed/indicator_comparison.csv`; SRS in `data_ecosystem.md`, now the main source, at state level only.*

**Multidimensional Poverty Index (MPI)**:

A measure of poverty that looks beyond income at deprivations in health, education and standard of living. India's national MPI, published by NITI Aayog, combines 12 indicators, including nutrition, child mortality, years of schooling, cooking fuel, sanitation, drinking water and housing, and is calculated from NFHS data. A household is considered poor if it is simultaneously deprived across enough of these.

*See: NITI Aayog SDG India Index in `data_ecosystem.md`, which uses an MPI based on NFHS-5. Several MPI inputs (child mortality, sanitation, cooking fuel) were dropped from the NFHS-6 fact sheet.*

**Sex Ratio At Birth (SRB)**:

The number of girls born per 1,000 boys. This value is expected to roughly equal 950, since slightly more boys than girls are born naturally. A ratio well below that can indicate sex-selective practices. NFHS measured it from mothers' birth histories, while CRS calculates it from registered births.

*See: dropped indicator #4 in `data/processed/indicator_comparison.csv`; CRS in `data_ecosystem.md` (state level, or district counts by place of occurrence).*

**Stunting, Wasting And Underweight**:

Measures of child undernutrition, each comparing a child's measurements with WHO growth standards. A child is said to be stunted if they are too short for their age (a sign of long-term undernutrition), wasted if too thin for their height (recent / acute undernutrition) and underweight if too light for their age (a mix of both). "Severe" means further below the standard than the usual cut-off.

*See: Child feeding & nutrition indicators, all kept in NFHS-6, in `data/processed/indicator_comparison.csv`.*

**Total Fertility Rate (TFR)**:

The average number of children a woman would have over her lifetime if she experienced the current birth rates at each age. A TFR of about 2.1 is termed as "replacement level" (the rate at which a population roughly replaces itself over time without migration).

*See: kept indicator in `data/processed/indicator_comparison.csv`; SRS in `data_ecosystem.md`, which also publishes TFR annually by state.*

**Unmet Need For Family Planning**:

The percentage of currently married women who want to stop having children (limiting) or delay their next birth (spacing) but are not using any contraceptive methods. It highlights the gap between what women want and what is provided by family planning services.

*See: kept indicators (total, spacing) and the added indicator (limiting) in `data/processed/indicator_comparison.csv`.*

**Aspirational Districts Programme (ADP)**:

A NITI Aayog programme launched in January 2018 to speed up development in 112 of India's most under-developed districts. Districts are ranked each month on their progress across 49 key performance indicators in five themes: Health & Nutrition, Education, Agriculture & Water Resources, Financial Inclusion & Skill Development, and Infrastructure. The results are published on the Champions of Change dashboard.

*See: Wayanad and Araria, the high-need districts used in this project.*

**Gram Panchayat (GP) And Gram Panchayat Development Plan (GPDP)**:

A Gram Panchayat is the elected local government for a village or group of villages and is the lowest tier of rural government in India. Every year, it prepares a Gram Panchayat Development Plan (GPDP), discussed in the Gram Sabha (the assembly of all voters in the village), that sets out local priorities and spending.

*See: Mission Antyodaya in `data_ecosystem.md`, whose gap report feeds into the GPDP (`sources.md` row 20).*

**Natural Division**:

A group of neighbouring districts within a state. It is the lowest level at which the Sample Registration System publishes estimates (for birth rate, death rate and infant mortality) since its sample is too small for reliable figures for individual districts.

*See: SRS in `data_ecosystem.md`; dropped indicator #26 (IMR) in `data/manual/alternative_sources.csv`.*

**ODF And ODF Plus (Open Defecation Free)**:

Sanitation statuses under the Swachh Bharat Mission. A village is declared ODF when no one defecates in the open. ODF Plus goes further: the village must sustain ODF and also manage solid and liquid waste. The top tier is ODF Plus (Model). Villages declare their own status at a Gram Sabha and the district arranges verification thereafter.

*See: SBM-G in `data_ecosystem.md`; the gap between declaration and verification (`sources.md` rows 17–18).*

**Place Of Occurrence vs Place Of Residence**:

Two ways to assign a birth or death to a district: by where it happened, or by where the person normally lives. CRS records events by place of occurrence, so districts with large hospitals (such as Patna) register births and deaths of people from surrounding districts. This can make their counts and ratios misleading.

*See: CRS in `data_ecosystem.md`; dropped indicators #4 and #26 in `data/manual/alternative_sources.csv`.*

## Terms Used In This Project

**Data Harmonisation**:

Bringing together various sources of data to ensure that there is no repetition of measurement and uniformity in terms of definition of concepts. The government referred to this, along with the recommendation of the Technical Advisory Committee, as the rationale behind excluding the indicators from NFHS-6. Critics argue that it removed independent checks on administrative data rather than simply avoiding duplication.

*See: `sources.md` rows 6, 8 (ministry) and 11 (critic).*

**Kept, Dropped And Added**:

The three categories used in this project to compare the NFHS-5 and NFHS-6 fact sheets. An indicator is kept if it appears in both (same name and group, or matched by hand when renamed), dropped if it appears only in NFHS-5, and added if it appears only in NFHS-6. The result is 88 kept, 43 dropped and 13 added.

*See: `data/processed/indicator_comparison.csv`; `scripts/compare_indicators.py`; `data/manual/manual_matches.csv`.*

**Proxy Indicator**:

A measure used in place of the one actually wanted, because it is related and available, but does not measure the same thing. For instance, the number of contraceptives handed out (from HMIS) is a proxy for the share of women using contraception, but it misses private-sector users and counts supplies that may not be used.

*See: the `district_proxy` category in `data/manual/alternative_sources.csv`. 20 of the 43 dropped indicators have only a district-level proxy.*