
# Cheapest Flights Within K Stops - Console Application (Python)

## Project Structure
- `main.py` - Console application. Usage: `python main.py input_examples/input1.json`
- `solver.py` - Contains the algorithm `cheapest_flight_within_k_stops`
- `tests/` - Pytest tests: `pytest -q`
- `input_examples/` - Sample JSON inputs
- `README.md` - This document

## Input JSON format
```json
{
  "n": 3,
  "flights": [[0,1,100], [1,2,100], [0,2,500]],
  "src": 0,
  "dst": 2,
  "k": 1
}
```
- `n`: number of nodes (0..n-1)
- `flights`: list of [u, v, w]
- `src`, `dst`, `k`: as per LeetCode problem

## Algorithm
Uses a Bellman-Ford like relaxation limited to `k+1` edge-relaxation rounds to find the cheapest path with at most `k` stops.
