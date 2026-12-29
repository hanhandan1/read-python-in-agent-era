[简体中文](../CONTRIBUTING.md) · [Contents](SUMMARY.md)

# Editing a lesson

[Studio 1.1 maintenance and offline build](../visualizations/studio/README.md) · Run `node tests/studio.cjs` to verify the interactive exercises.

Report chapter, interpreter, input, expected output and observation. Use synthetic data and remove paths or credentials. Keep both language editions aligned. Explain why each step exists and link prior concepts.

Each lesson has two Python blocks matching its example and exercise. Change the expected output only after explaining a behavior change. Update recorded frames and answer keys together. Run `python tests/check.py` at the repository root. See [optional lab setup](frameworks/README.md). Inspect line numbers, errors, variable displays and narrow layouts in a browser separately.


Optional browser check with Playwright and Edge installed locally. Run `node tests/reader.cjs`. An offline browser checks both languages, guides, variants, self-checks, progress, themes and narrow screens.
