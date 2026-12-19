# Ensemble Vote Disagreement Map

Measure pairwise disagreement between classifiers and identify cases without a majority decision.

![Sample run from Ensemble Vote Disagreement Map](docs/demo.webp)

## Run

Install Python 3.11 or newer. Run these commands from the repository root.

```sh
python app.py sample.json
```

Replace `sample.json` with a JSON file following the same structure. The app prints a JSON report to standard output.

Supply one equally ordered list of predicted class labels per model. A majority must exceed half of the votes. Case numbers are one-based.

## Verify

Run `python check.py` with Python 3.11 or newer after the build step when applicable. The check verifies the bundled scenario and confirms that an invalid input returns an error.

## Report field `unanimous`

Find one-based cases where every model agrees. JSON input supports UTF-8 with or without a byte order mark.
