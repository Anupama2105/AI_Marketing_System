def get_prediction(data):
    """
    Simulates fetching a prediction from Person 1's model.
    data can contain budget, region, product, etc.
    Returns recommendations and suggested adjustments.
    """
    budget = data.get("budget", 1000)
    region = data.get("region", "Global")
    
    if budget < 500:
        recommendation = "Low budget detected. Focus purely on high-converting channels like Meta Ads."
        adjustment = {"meta_weight": 0.8, "google_weight": 0.2}
    else:
        recommendation = f"Sufficient budget for {region}. Spread across channels for maximum reach."
        adjustment = {"meta_weight": 0.5, "google_weight": 0.5}
        
    return {
        "recommendation": recommendation,
        "adjustment": adjustment
    }