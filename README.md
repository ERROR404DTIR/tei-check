# TEICheck

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="TEICheck animated banner" width="100%"></p>

TEICheck gives digital-humanities editors a quick structural report before a TEI document is deposited or transformed. It uses Python's built-in XML parser and never downloads a schema.

## Features
- Checks the TEI P5 root namespace and root element.
- Looks for teiHeader, fileDesc, titleStmt, publicationStmt and sourceDesc.
- Checks for a text element and reports div, p and word counts.
- Reports XML parse errors with line and column details.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py edition.xml
python3 main.py edition.xml --json
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
Input is one local XML file. Output is a structural report with missing sections and basic text counts.

## Scope
TEICheck is not a full RELAX NG or Schematron validator. Project-specific TEI customizations should still be checked against their declared schema.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).
