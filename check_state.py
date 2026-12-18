import os

path = r'C:\Users\KALLU\.gemini\antigravity\scratch\GridPulse\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

print('index.html size:', len(content))
print('Has e1AlgoCardContainer:', 'e1AlgoCardContainer' in content)
print('Has e2AlgoCardContainer:', 'e2AlgoCardContainer' in content)
print('Has reset budget 100kW:', 'Reset Budget to 100 kW' in content or 'resetBudget' in content)
print('Has title highlight:', 'title-highlight-box' in content or 'Dr. Prema A' in content)
print('Has selectE1Algo:', 'selectE1Algo' in content)
print('Has selectE2Algo:', 'selectE2Algo' in content)

# Check E1 algorithm pills
e1_pills = [
    'Hash Map', 'Validation', 'Circular queue', 'Running sum', 'Upper bound', 'Threshold classification', 'Indexed Max-Heap', 'Hash Set'
]
for p in e1_pills:
    print(f'E1 Pill {p}:', p in content)

# Check E2 algorithm pills
e2_pills = [
    'FIFO queue', 'Ticket lock', 'Critical section', 'Atomic transaction', 'Idempotency', 'Append-only audit'
]
for p in e2_pills:
    print(f'E2 Pill {p}:', p in content)
