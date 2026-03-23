THRESHOLDS = {
    "NO2": 0.2,
    "PM10": 150,
    "PM2.5": 75
}


def create_event_flag(df):
    event_flag = (
        (df["NO2"] >= THRESHOLDS["NO2"]) |
        (df["PM10"] >= THRESHOLDS["PM10"]) |
        (df["PM2.5"] >= THRESHOLDS["PM2.5"])
    ).astype(int)

    df = df.copy()
    df["event_flag"] = event_flag
    return df

def apply_rule_based_correction(df, predictions):
    corrected = predictions.copy()

    for i, row in df.iterrows():
        if (
            row["NO2"] >= THRESHOLDS["NO2"] and
            row["PM10"] >= THRESHOLDS["PM10"] and
            row["PM2.5"] >= THRESHOLDS["PM2.5"]
        ):
            corrected[i] = 3

    return corrected