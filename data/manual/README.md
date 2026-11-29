# Manual Corrections

These files store decisions made manually after reviewing the source PDFs. The scripts read them automatically.

## name_overrides.csv
The names of indicators which were not extracted properly from the PDF were manually typed from the table. The reason for this is listed in each row. These rows have `name_source = manual` in the indicators list.

## manual_matches.csv
Indicators from NFHS-5 and NFHS-6 that have been renamed but essentially represent the same indicator. Identified manually; `match_method = manual` in `indicator_comparison.csv`.

## Reviewed and not matched
`compare_indicators.py` identifies these as similar. They have been reviewed and kept separate:

| NFHS-6 | NFHS-5 | Why They Differ |
|---|---|---|
| #10 Households with any usual female members owning a house and/or land | #121 Women owning a house and/or land | Change in unit from individual women to households |
| #46 Children 12-23 months who received any vaccine | #65 3 doses of penta or hepatitis B vaccine | Receiving any vaccine is not identical to a specific 3-dose series |
| #52 Children 12-23 months who received birth dose of hepatitis B vaccine | #65 3 doses of penta or hepatitis B vaccine | Single dose at birth differs from receiving 3 doses |