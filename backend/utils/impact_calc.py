def calculate_impact(size_in_gb):
    """Calculate storage, cost, CO2 savings."""
    cost_per_tb = 10000
    co2_per_tb = 50

    size_in_tb = size_in_gb / 1024
    cost_saved = size_in_tb * cost_per_tb
    co2_saved = size_in_tb * co2_per_tb

    return {
        "storage_saved_gb": size_in_gb,
        "cost_saved_inr": round(cost_saved,2),
        "co2_reduced_kg": round(co2_saved,2)
    }
