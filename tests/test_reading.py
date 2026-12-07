from pathlib import Path
import pandas as pd
import yaml

DATA = Path(__file__).parent.parent / "results" / "ragas_scores.csv"
GATE = Path(__file__).parent.parent / "gate_config" / "regression_gate.yml"

with open(GATE, "r", encoding="utf-8") as file:
    config = yaml.safe_load(file)

def test_reading():
    df = pd.read_csv(DATA)
    assert len(df) == 14

def test_dataquality():
    df = pd.read_csv(DATA)
    assert not df['faithfulness'].isna().any(), "Empty values found!"
    assert (df['faithfulness'].between(0,1)).all(), "Some values outside the boundaries"

def test_faithfulness_check():
    df = pd.read_csv(DATA)

    fait_mean = df['faithfulness'].mean()
    baseline = config['faithfulness']['baseline']
    tolerance = config['faithfulness']['tolerance']


    assert fait_mean >= (baseline - tolerance), "mean faithfulness dropped below baseline minus tolerance"