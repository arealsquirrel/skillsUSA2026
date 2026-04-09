#!/usr/bin/env python3
# -*- coding:utf-8 -*-
# Towel 2017

from math import ceil, sqrt


def bsgs(g, h, p):
    '''
    Solve for x in h = g^x mod p given a prime p.
    If p is not prime, you shouldn't use BSGS anyway.
    '''
    N = ceil(sqrt(p - 1))  # phi(p) is p-1 if p is prime

    # Store hashmap of g^{1...m} (mod p). Baby step.
    tbl = {pow(g, i, p): i for i in range(N)}

    # Precompute via Fermat's Little Theorem
    c = pow(g, N * (p - 2), p)

    # Search for an equivalence in the table. Giant step.
    for j in range(N):
        y = (h * pow(c, j, p)) % p
        if y in tbl:
            return j * N + tbl[y]

    # Solution not found
    return None

p = 12872373972434369755546791227109458718139699908453129217428433114385747769624830069
g = 5610383405866201169440511101901515526191751145800428474377189962063863488455232569
a = 8609100556548895921316618325058143420869296855572380396786233814825340651593057374
A = 146314301260227600980193647326937631292821347598873444373079269683753446435127894

print(bsgs(g, A, p))


