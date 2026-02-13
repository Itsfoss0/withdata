#!/usr/bin/env python3

from utils.profiler import profiler


list_a = [number for number in range(0, 1000000)]

list_b = [number for number in range(0, 1000000)]


@profiler
def add_with_for(A, B):
    C = []
    for idx, _ in enumerate(A):
        C.append(A[idx] + B[idx])
    return C


print(add_with_for(list_a, list_b))
