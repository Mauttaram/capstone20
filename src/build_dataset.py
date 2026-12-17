"""Flatten the raw openFDA FAERS JSON-lines files into one compact, one-row-per-report table.

Input : data/faers_leukemia/faers_leukemia_<year>.jsonl.gz  (from download_faers.py)
Output: data/processed/reports_raw.parquet

Nothing is cleaned here (no dedup, no filtering) so the cleaning steps stay visible in the notebook.
Run:  python src/build_dataset.py
"""
import glob, gzip, json, os
from multiprocessing import Pool
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, "data", "faers_leukemia", "faers_leukemia_*.jsonl.gz")
OUT = os.path.join(ROOT, "data", "processed", "reports_raw.parquet")
SERIOUS_FLAGS = ["seriousnessdeath", "seriousnesshospitalization", "seriousnesslifethreatening",
                 "seriousnessdisabling", "seriousnesscongenitalanomali", "seriousnessother"]


def flatten(rec):
    p = rec.get("patient") or {}
    drugs = p.get("drug") or []
    row = {
        "report_id": rec.get("safetyreportid"),
        "version": rec.get("safetyreportversion"),
        "receive_date": rec.get("receivedate"),
        "report_type": rec.get("reporttype"),
        "country": rec.get("occurcountry") or rec.get("primarysourcecountry"),
        "reporter_qualification": (rec.get("primarysource") or {}).get("qualification"),
        "serious": rec.get("serious"),
        "age": p.get("patientonsetage"),
        "age_unit": p.get("patientonsetageunit"),
        "sex": p.get("patientsex"),
        "weight_kg": p.get("patientweight"),
        # reactions are already MedDRA Preferred Terms
        "reactions": [r.get("reactionmeddrapt") for r in (p.get("reaction") or []) if r.get("reactionmeddrapt")],
        # one entry per drug: characterization 1=suspect, 2=concomitant, 3=interacting
        "drug_char": [d.get("drugcharacterization") for d in drugs],
        "drug_name": [((d.get("activesubstance") or {}).get("activesubstancename") or d.get("medicinalproduct") or "").upper()
                      for d in drugs],
        "drug_indication": [(d.get("drugindication") or "").upper() for d in drugs],
    }
    for f in SERIOUS_FLAGS:
        row[f] = rec.get(f)
    return row


def load_year(path):
    with gzip.open(path, "rt") as fh:
        return pd.DataFrame([flatten(json.loads(line)) for line in fh])


if __name__ == "__main__":
    files = sorted(glob.glob(RAW))
    with Pool(5) as pool:
        frames = pool.map(load_year, files)
    df = pd.concat(frames, ignore_index=True)
    df.to_parquet(OUT, index=False)
    print(f"{len(df):,} reports from {len(files)} files -> {OUT}")
