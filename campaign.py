import random

def simulate_campaign(budget, region, platform_weight=0.5):
    # Simulate Base Campaign for a single platform based on its assigned budget weight
    platform_budget = budget * platform_weight
    impressions = int(platform_budget * random.uniform(5, 10))
    clicks = int(impressions * random.uniform(0.01, 0.05))
    conversions = int(clicks * random.uniform(0.05, 0.15))
    cost = int(platform_budget * random.uniform(0.8, 1.0))
    
    return {
        "impressions": impressions,
        "clicks": clicks,
        "conversions": conversions,
        "cost": cost
    }

def simulate_retargeting(clicks, conversions):
    # Retarget users who did not convert
    unconverted_users = clicks - conversions
    if unconverted_users <= 0:
        return {"impressions": 0, "clicks": 0, "conversions": 0, "cost": 0}
        
    retarget_impressions = int(unconverted_users * random.uniform(1.0, 3.0))
    retarget_clicks = int(retarget_impressions * random.uniform(0.05, 0.15))
    retarget_conversions = int(retarget_clicks * random.uniform(0.15, 0.30))
    retarget_cost = int(retarget_clicks * random.uniform(0.5, 1.0))
    
    return {
        "impressions": retarget_impressions,
        "clicks": retarget_clicks,
        "conversions": retarget_conversions,
        "cost": retarget_cost
    }

def run_full_simulation(budget, region, prediction_adj):
    meta_weight = prediction_adj.get("meta_weight", 0.5)
    google_weight = prediction_adj.get("google_weight", 0.5)
    
    meta_data = simulate_campaign(budget, region, platform_weight=meta_weight)
    google_data = simulate_campaign(budget, region, platform_weight=google_weight)
    
    meta_retarget = simulate_retargeting(meta_data["clicks"], meta_data["conversions"])
    google_retarget = simulate_retargeting(google_data["clicks"], google_data["conversions"])
    
    return {
        "Meta Ads": meta_data,
        "Google Ads": google_data,
        "Meta Retargeting": meta_retarget,
        "Google Retargeting": google_retarget
    }