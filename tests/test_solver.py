import sys, os, pytest
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from solver import cheapest_flight_within_k_stops

def test_direct_cheaper():
    n = 3
    flights = [(0,1,100),(1,2,100),(0,2,500)]
    assert cheapest_flight_within_k_stops(n, flights, 0, 2, 0) == 500

def test_with_one_stop():
    n = 3
    flights = [(0,1,100),(1,2,100),(0,2,500)]
    assert cheapest_flight_within_k_stops(n, flights, 0, 2, 1) == 200

def test_no_path():
    n = 3
    flights = [(0,1,100)]
    assert cheapest_flight_within_k_stops(n, flights, 0, 2, 1) == -1

def test_zero_stops_source_equals_dest():
    n = 1
    flights = []
    assert cheapest_flight_within_k_stops(n, flights, 0, 0, 0) == 0

def test_example_from_prompt():
    n = 4
    flights = [(0,1,100),(1,2,100),(2,3,100),(0,3,500)]
    # With k=1, cheapest from 0->3 is direct 500 (via 0->1->2->3 needs 3 stops)
    assert cheapest_flight_within_k_stops(n, flights, 0, 3, 1) == 500

def test_negative_weights_not_expected():
    # Problem states non-negative weights; function should still work with non-negative
    n = 2
    flights = [(0,1,0)]
    assert cheapest_flight_within_k_stops(n, flights, 0, 1, 0) == 0

def test_large_graph_max_constraints():
    n = 100
    flights = []
    # Create a simple chain 0->1->2->...->99 with high costs
    for i in range(n - 1):
        flights.append([i, i + 1, 10_000])
    src, dst, k = 0, 99, 99
    assert cheapest_flight_within_k_stops(n, flights, src, dst, k) == 10_000 * 99

def test_no_flights():
    n = 5
    flights = []
    src, dst, k = 0, 4, 2
    assert cheapest_flight_within_k_stops(n, flights, src, dst, k) == -1

def test_duplicate_flights_handling():
    n = 3
    flights = [[0, 1, 100], [0, 1, 200], [1, 2, 100]]
    src, dst, k = 1, 2, 1
    # Even if duplicates exist, function should still find the cheapest valid route
    assert cheapest_flight_within_k_stops(n, flights, 0, 2, 1) == 200
    
def test_minimum_input():
    n = 2
    flights = [[0, 1, 1]]
    src, dst, k = 0, 1, 0
    assert cheapest_flight_within_k_stops(n, flights, src, dst, k) == 1
