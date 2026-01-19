def simulate_silent_data_corruption(df):
    corrupted = df.copy()
    corrupted["total_demand"] *= 5  # silent inflation
    return corrupted
