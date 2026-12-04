# Worth AI Open Source

A small, auditable Python starter for organizing motorcycle aftermarket fitment research. It normalizes vehicle and part identifiers, records source-backed fitment claims, and compares a requested vehicle to those records. It is a research aid: a match is a candidate for review, never a safety certification or proof of fit.

This repository is an independent open-source project. It contains no Worth BI code, ERP exports, customer information, credentials, or production catalog data.

## What it does

- Defines a documented JSON format for vehicle applications and evidence.
- Normalizes common identifier formatting differences without guessing aliases.
- Returns `exact_candidate`, `no_match`, or `needs_review` with reasons.
- Includes a tiny synthetic dataset and deterministic tests using only Python's standard library.

## Quick start

Requires Python 3.10 or newer. From this directory:

```sh
python -m unittest discover -s tests -v
PYTHONPATH=src python -m worth_ai_open_source examples/fitment_sample.json 2021 Honda CB500F
```

The example data is fictional and illustrative. Replace it only with data you are permitted to use and cite the source and date for every fitment assertion.

## Data shape

A record has a stable `part_number`, a vehicle application (`year`, `make`, `model`), a claim status, and at least one evidence item. Evidence contains a source label, URL or document reference, retrieval date, and a short note. See [`docs/data-model.md`](docs/data-model.md) and [`examples/fitment_sample.json`](examples/fitment_sample.json).

## Responsible use

Always verify fitment against the manufacturer's current catalog and installation instructions before purchase or installation. Do not infer fitment from similarity, user-submitted text, or this tool's candidate result. Brakes, steering, suspension, tires, engine, and other safety-critical components require qualified human review. Keep provenance and uncertainty visible; correct or withdraw unsupported claims.

## Project status

Early starter project. No adoption, external contributors, or compatibility coverage is claimed. See [the roadmap](docs/roadmap.md) for intended next steps.

## Contributing and security

Read [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). Please do not open public issues containing secrets, personal data, or proprietary catalog exports.

## License

MIT; see [LICENSE](LICENSE).
