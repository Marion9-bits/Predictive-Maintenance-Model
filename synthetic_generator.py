import numpy as np
import pandas as pd

def generate_data(n=5000):
    data = {
        "temperature": np.random.normal(70, 10, n),
        "ambient_temp": np.random.normal(25, 5, n),
        "pressure": np.random.normal(30, 8, n),
        "load": np.random.uniform(0, 100, n),
        "vibration": np.random.normal(5, 2, n),
        "rpm": np.random.randint(1000, 5000, n)
    }

    df = pd.DataFrame(data)

    df['failure'] = (
        (df['temperature'] > 85) |
        (df['vibration'] > 7)
    ).astype(int)

    df.to_csv("sample_data.csv", index=False)

if _name_ == "_main_":
    generate_data()