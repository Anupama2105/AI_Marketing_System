import importlib

modules = ['streamlit', 'ad_copy', 'campaign', 'integration', 'metrics', 'optimizer']
for mod in modules:
    try:
        m = importlib.import_module(mod)
        print(f'import {mod}: OK')
        if mod == 'streamlit':
            print('streamlit version', m.__version__)
    except Exception as e:
        print(f'import {mod}: FAILED -> {type(e).__name__} {e}')

from ad_copy import generate_ad_copy
from campaign import simulate_campaign
from integration import get_ai_prediction
from metrics import calculate_metrics
from optimizer import optimize_campaign

product = 'Smartphone'
audience = get_ai_prediction(25, 'tech')
ad = generate_ad_copy(product, audience)
data = simulate_campaign()
metrics = calculate_metrics(data)
decision = optimize_campaign(metrics)

print('\nSample output:')
print('audience:', audience)
print('ad:', ad)
print('data:', data)
print('metrics:', metrics)
print('decision:', decision)
