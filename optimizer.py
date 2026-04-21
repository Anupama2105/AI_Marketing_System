def optimize_campaign(metrics):
    ctr = metrics["CTR"]
    cr = metrics["Conversion Rate"]

    if ctr < 0.02:
        return " Low CTR → Improve Ad Creative"
    elif cr < 0.1:
        return " Low Conversion → Improve Landing Page"
    else:
        return " Good Performance → Scale Campaign"