import json

def process_dataset(input_path, output_path):
    with open(input_path, 'r') as f:
        data = json.load(f)
    
    # Round XYZ to 3 decimals (~100m precision)
    def round_xyz(points):
        return [[round(x, 3), round(y, 3), round(z, 3)] for x, y, z in points]
    
    def round_list(values):
        if not values:
            return values
        return [round(v, 3) if isinstance(v, float) else v for v in values]
    
    # Round all data
    processed = {
        'meta': data['meta'],
        'slots': {
            'points_xyz': [round_xyz(pts) for pts in data['slots']['points_xyz']],
            'density': [round_list(dens) for dens in data['slots']['density']],
            'info_positions': [round_xyz(pos) for pos in data['slots']['info_positions']]
        },
        'series': {
            key: [round(v, 3) if isinstance(v, (float, int)) and key != 'clusters' else v 
                  for v in values]
            for key, values in data['series'].items()
        }
    }
    
    # Write compact JSON
    with open(output_path, 'w') as f:
        json.dump(processed, f, separators=(',', ':'))
    
    import os
    orig_size = os.path.getsize(input_path) / 1024 / 1024
    new_size = os.path.getsize(output_path) / 1024 / 1024
    print(f"✓ {output_path}")
    print(f"  Original: {orig_size:.2f} MB → Rounded: {new_size:.2f} MB")
    print(f"  Reduction: {(1 - new_size/orig_size)*100:.1f}%")
    print(f"  Precision: 3 decimals (~100m accuracy)")

# Process both datasets
process_dataset(
    'simulations/five-relays-1000-validators/data.json',
    'five-relays-full.json'
)
print()
process_dataset(
    'simulations/two-homogeneous-relay-1000-validators/data.json',
    'two-relays-full.json'
)
