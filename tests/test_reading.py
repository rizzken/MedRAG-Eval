from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "results" / "ragas_scores.csv"

def test_reading():
    df = pd.read_csv(DATA)
    assert len(df) == 14