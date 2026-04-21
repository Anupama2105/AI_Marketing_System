def calculate_metrics(data):
    impressions = data.get("impressions", 0)
    clicks = data.get("clicks", 0)
    conversions = data.get("conversions", 0)
    cost = data.get("cost", 0)

    ctr = clicks / impressions if impressions > 0 else 0
    cpc = cost / clicks if clicks > 0 else 0
    
    # Assume an average of $50 revenue per conversion
    revenue = conversions * 50
    roi = (revenue - cost) / cost if cost > 0 else 0

    return {
        "CTR": round(ctr, 4),
        "CPC": round(cpc, 2),
        "ROI": round(roi, 2)
    }