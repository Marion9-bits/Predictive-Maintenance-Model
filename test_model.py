from ml.features import create_features
import pandas as pd


def test_feature_engineering():
    df = pd.DataFrame({
        "temperature": [80],
        "ambient_temp": [25],
        "pressure": [30],
        "load": [50],
        "vibration": [5],
        "rpm": [2000]
    })

    result = create_features(df)

    assert "temp_diff" in result.columns
    assert "pressure_ratio" in result.columns
    assert "vibration_energy" in result.columns