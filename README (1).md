# Task 01 – Inventory Lab Assets

**Security Analyst Internship | Project-Based Learning**

## Submission contents
- `input_practice_data.csv` – transcription of the 24 supplied fictional event records (6 fields).
- `data_dictionary.csv` – field meanings copied from the supplied data dictionary.
- `asset_register.csv` – required asset register, grouped by supplied asset identifier.
- `validation_results.csv` and `validation_log.txt` – three validation cases with expected and observed outcomes.
- `build_asset_register.py` – reproducible Python script to validate the input and rebuild the register.
- `source_task_brief.pdf` – uploaded task instructions and supplied source pages.

## Tools and reproduction
Python 3 (standard library only) and a spreadsheet/CSV viewer are sufficient. No external packages or network access are required.

1. Keep all files in this folder.
2. Run: `python build_asset_register.py`
3. The script reads `input_practice_data.csv`, checks required fields and allowed severity/decision values, and writes `asset_register_rebuilt.csv`.

## Method
The source practice data contains 24 records and six fields: `event_id`, `asset`, `service`, `severity`, `event_type`, and `decision`. The register groups records by the unique supplied `asset` value and summarizes the observed services, severities, event types, and decisions.

## Assumptions and limitations
- All records are treated as fictional practice data, as stated in the task guide.
- Only asset identifiers present in the supplied records are included: LAB-01, LAB-02, and LAB-03.
- **Owner information is not present in the supplied six-field data or data dictionary.** The owner column is therefore explicitly marked `Not supplied`; no owner has been inferred or fabricated. Obtain an owner mapping from the task provider if named owners are mandatory.
- The source includes event records, not a separate physical inventory (such as model, serial number, location, or purchase date). Those fields are not invented.
- The three validation cases demonstrate a normal input, empty input, and invalid severity (`critical`) as a documented constraint test. The invalid value is used only in an isolated synthetic test and is not added to the supplied input file.
- The supplied validation template was blank, so its columns were populated with the observed test results.

## Validation rules
- Input must contain records and all six required columns.
- `event_id` and `asset` must be present.
- `severity` must be one of `low`, `medium`, `high`.
- `decision` must be one of `allow`, `deny`, `review`.

## Source-to-output workflow
Uploaded task PDF → transcribed supplied records and dictionary → validated input → grouped by asset → generated asset register → recorded validation evidence.

**Data classification:** Synthetic / fictional practice data only.
