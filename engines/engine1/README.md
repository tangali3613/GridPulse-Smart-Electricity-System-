# Engine 1: Reading Ingestion & Anomaly Detection (DSA)
**Owner:** Sanjeev Kulkarni (`02FE24BCS140`)  
**Foundational Course:** Data Structures & Algorithms  
**Relevant Requirements:** FR3, FR4, FR6, FR7, FR8, NFR2, NFR7  

## Technical Overview
Engine 1 ingests simulated meter readings, maintains rolling averages and standard deviations in $O(1)$ time without rescanning history, and detects consumption spikes using both department baseline rules and statistical thresholds. Simultaneous anomalies are ranked with a Max-Heap Priority Queue.

## Core Mechanisms
1. **Hash Map Meter Store ($O(1)$):** Constant-time lookup of department meter state.
2. **Defensive Guard Clauses:** Rejects negative, non-numeric, or corrupted values.
3. **Hash Set Deduplication:** Filters retransmissions by `(meter_id, timestamp)`.
4. **Circular Buffer Sliding Window ($O(1)$):** Bounded queue holding last $N$ readings.
5. **Running Sums ($\Sigma x, \Sigma x^2$):** Computes rolling mean and $\sigma$ in $O(1)$.
6. **Baseline Upper Bound:** $\text{Limit} = \text{Average} + 100\text{ kWh}$.
7. **Baseline Protection:** Exceeded readings are barred from entering the window to prevent baseline drift.
8. **Max-Heap Priority Queue ($O(\log N)$):** Ranks simultaneous alerts by severity score.

## How to Run Standalone
```powershell
python -m engines.engine1.main
python -m unittest engines.engine1.test_main
```
