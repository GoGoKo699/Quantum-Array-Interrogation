# Reproducing the examples

Use Python 3.10 or later with the standard library. Keep assertions enabled. From the repository root run

> `python3 verification/check.py`

The script enumerates ordered visits and the Walsh characters they realize, then separately enumerates all binary masks satisfying each pair of capacities. It compares the entire families and verifies balancing for side lengths 2 and 3 up to four queries. The two-by-two counts must be 1, 2, 7, 10 and 16. These tests do not establish the adaptive converse or asymptotic law.

[Scientific arguments](../science/README.md) · [Source](check.py)
