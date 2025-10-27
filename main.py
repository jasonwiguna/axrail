
import json
import sys
from solver import cheapest_flight_within_k_stops

def load_input(path: str):
    with open(path, 'r') as f:
        return json.load(f)

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <input_json_path>")
        sys.exit(1)
    path = sys.argv[1]
    data = load_input(path)
    # Expecting fields: n, flights, src, dst, k
    n = data['n']
    flights = data['flights']  # list of [source,destination,cost]
    src = data['src']
    dst = data['dst']
    k = data['k']
    # Convert flights to tuples
    flights_t = [tuple(f) for f in flights]
    ans = cheapest_flight_within_k_stops(n, flights_t, src, dst, k)
    print(ans)

if __name__ == '__main__':
    main()
