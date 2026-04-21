def generate_ad_copy(product, budget, region, prediction):
    headline_1 = f"🔥 Best Deals on {product} in {region}!"
    headline_2 = f"Don't Miss Out: {product} on Sale!"
    
    description_1 = f"Looking for {product}? We have the best options suited for you. Check it out!"
    description_2 = f"Special offer for our {region} customers! Treat yourself with a new {product} today."
    
    cta_1 = "Shop Now"
    cta_2 = "Learn More"

    return {
        "headlines": [headline_1, headline_2],
        "descriptions": [description_1, description_2],
        "ctas": [cta_1, cta_2]
    }