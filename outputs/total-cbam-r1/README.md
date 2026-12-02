# TOTAL CBAM R1 — public working pack (02 December 2026)

Draft only; no CTIC legal approval or client release. Reuse existing files: no binary deck replacement. The GitHub project remains public; do not add client records, commercial prices, IDs or internal files.

## Start here
- [Enterprise field guide and webinar addendum](enterprise_guide_vi.md): client-ready subject matter for technical review, not a new slide deck.
- [Verification and Registry procedure](verification_registry_vi.md) and [verifier evidence register](verifiers.csv).
- [2026 benchmark starter](benchmark_2026_sample.csv): 33 normalized rows (selected codes only), Column A/B kept separate; not full table and not a 2027 lookup.
- [Default value template](default_value_template.csv): deliberately empty; only populate from corrected binding country/CN/route/year tables, not restricted IEA workbook.
- [Scenario input](scenario.json), [calculator](calculator.py), [tests](test_calculator.py). Run from this directory: python calculator.py scenario.json; python -m unittest -v test_calculator.py.
- [Source and translation gap addendum](source_update_vi.md).
- [Delivery inventory](delivery_manifest.md).

All example numbers other than identified benchmark table values are synthetic. Calculator uses explicitly selected report-scope SEE and supplied SEFA for complex goods or simple-goods Eq.2/3 for actual data; it is a pre-carbon-price illustrative exposure model, not Registry declaration, not a full MRV workbook. Unmatched CN/route/year fails closed. Carbon-price credit, rounding/surrender timing, complex default-route rules and electricity excluded. No suggestion to use the sample as a substitute for official data.
