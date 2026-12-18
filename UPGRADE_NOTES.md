# Upgrade notes – single language selector and safe terminology matching

## Changes in this build

1. Removed the duplicate English/Hindi/Marathi button group. The single language dropdown now controls the selected interface language and input language.
2. Added a visible clinical-safety notice: this is a terminology mapper, not a diagnosis or prescribing tool.
3. Updated terminology similarity triage:
   - 85–100%: strong terminology similarity candidate; doctor verification is still required.
   - 65–84%: manual review required.
   - 50–64%: low similarity; manual review required.
   - Below 50%: no suitable match; no terminology code candidate is presented.
4. Removed fabricated alternative scores from exact-match results.
5. Fixed the patient-registration form reset bug by retaining the form reference before awaiting the API response.
6. Updated explainability text, UI thresholds, README and test assertions to match the new policy.

## Important safety limitation

The percentages are algorithmic similarity scores, not clinical accuracy, disease probability, or treatment suitability. The application does not recommend medicines, doses, or treatment. All suggested terminology and codes require qualified clinician review. These thresholds are research heuristics and should be calibrated against a validated, expert-labelled dataset before any real-world clinical use.

## Windows startup

From the extracted project root:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python run.py
```

Open `http://127.0.0.1:5000/dashboard` for the doctor workspace and `http://127.0.0.1:5000/portal` for terminology mapping.
