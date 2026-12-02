
import joblib
import numpy as np
import pandas as pd

_bundle = joblib.load("smarttrack_bundle.joblib")

def recommend(student: dict, top_n: int = 3) -> dict:
    """student: {column_name: value}. Missing questions are imputed automatically."""
    pipe = _bundle["pipeline"]
    row = pd.DataFrame([{c: student.get(c, np.nan) for c in _bundle["feature_columns"]}])
    probs = pipe.predict_proba(row)[0]
    ranked = sorted(zip(pipe.classes_, probs), key=lambda x: -x[1])
    ranked = [(str(t), float(p)) for t, p in ranked]
    return {
        "top_tracks": ranked[:top_n],   # [(track, probability), ...]
        "all_tracks": ranked,           # all 10 tracks, best first
    }
