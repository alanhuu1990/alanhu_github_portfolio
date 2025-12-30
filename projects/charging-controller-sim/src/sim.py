
"""Generic charging‑controller simulation (sanitized).
Emits synthetic telemetry and a simple multi‑stage charge profile.
"""
import math, csv
from pathlib import Path

out = Path(__file__).parent.parent / 'data' / 'synthetic_telemetry.csv'
out.parent.mkdir(parents=True, exist_ok=True)

with out.open('w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['t_s','vin_V','bat_V','temp_C','stage'])
    for t in range(0, 600):
        stage = 'CC' if t < 300 else 'CV'
        vin = 48.0 + 0.1*math.sin(t/20)
        bat = 36.0 + 0.01*t if t < 300 else 39.0 + 0.002*(t-300)
        temp = 25.0 + 0.05*math.sin(t/30)
        w.writerow([t, round(vin,3), round(bat,3), round(temp,2), stage])

print(f"Wrote synthetic telemetry to {out}")
