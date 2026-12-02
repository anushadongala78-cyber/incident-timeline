# Incident Timeline

Convert a synthetic incident worksheet into a chronological CSV. It normalizes time zones to UTC, keeps event IDs for traceability, and separates observations from hypotheses.

```sh
python timeline.py examples/events.csv > timeline.csv
python -B -m unittest discover -v
```

Use the optional kind filter to export just observations or just hypotheses. The full worksheet is still validated.

The input columns are `event_id`, `timestamp`, `kind`, and `summary`. Use a timezone offset on every timestamp and `observation` or `hypothesis` for `kind`. Duplicate IDs and invalid rows fail the import. Cells that might be evaluated as spreadsheet formulas are escaped on export. The tool works on local files and the example is fictional.
