import json
import random

# Load full data
with open('simulations/five-relays-1000-validators/data.json', 'r') as f:
    data = json.load(f)

# Random sample of 500 slots (half the data, should capture dynamics)
random.seed(42)
sample_indices = sorted(random.sample(range(data['meta']['n_slots']), 500))

# Round XYZ to 2 decimals (~1km precision on sphere)
def round_xyz(points):
    return [[round(x, 2), round(y, 2), round(z, 2)] for x, y, z in points]

# Round metrics to 2 decimals
def round_list(values):
    if not values:
        return values
    return [round(v, 2) if isinstance(v, float) else v for v in values]

sample = {
    'meta': {
        **data['meta'],
        'n_slots': 500,
        'original_slots': sample_indices
    },
    'slots': {
        'points_xyz': [round_xyz(data['slots']['points_xyz'][i]) for i in sample_indices],
        'density': [round_list(data['slots']['density'][i]) for i in sample_indices],
        'info_positions': [round_xyz(data['slots']['info_positions'][i]) for i in sample_indices]
    },
    'series': {
        key: [round(values[i], 2) if isinstance(values[i], (float, int)) and key != 'clusters' 
              else values[i]
              for i in sample_indices]
        for key, values in data['series'].items()
    }
}

# Write compact
with open('sample_data.json', 'w') as f:
    json.dump(sample, f, separators=(',', ':'))

import os
size_mb = os.path.getsize('sample_data.json') / 1024 / 1024
print(f"✓ Random sample: 500 slots from {data['meta']['n_slots']}")
print(f"✓ Coordinates rounded to 2 decimals (~1km precision)")
print(f"✓ File size: {size_mb:.2f} MB (was 67 MB)")
print(f"✓ Reduction: {(1 - size_mb/67)*100:.1f}%")
print(f"✓ Should capture temporal dynamics better")
