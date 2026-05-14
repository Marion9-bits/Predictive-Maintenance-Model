import pandas as pd

def create_features(df):
    df = df.copy()

    df['temp_diff'] = df['temperature'] - df['ambient_temp']
    df['pressure_ratio'] = df['pressure'] / (df['load'] + 1)
    df['vibration_energy'] = df['vibration'] ** 2 * df['rpm']

    df['health_index'] = (
        df['temp_diff'] * 0.3 +
        df['pressure_ratio'] * 0.4 +
        df['vibration_energy'] * 0.3
    )

    return df