#!/usr/bin/env python
# -*- coding: utf-8 -*-
# chi2.py: Chi-squared statistic from a contingency table
#
# Description:
# Compute a chi-squared statistic from a contingency table. This sample is written for Python
# 2.
#
# Author: id774 (More info: https://id774.net)
# Source Code: https://github.com/id774/sandbox
# License: The GPL version 3, or LGPL version 3 (Dual License).
# Contact: idnanashi@gmail.com
#
# Usage:
#     python3 chi2.py
#
# Requirements:
# - Python 3, although the source was originally written for Python 2
#

import sys

def chi2(count):
    total = 0.0
    xn = len(count)
    yn = len(count[0])
    xcount = [0] * xn
    ycount = [0] * yn
    for x in xrange(xn):
        for y in xrange(yn):
            a = count[x][y]
            total += a
            xcount[x] += a
            ycount[y] += a

    v = 0.0
    for x in xrange(xn):
        for y in xrange(yn):
            F = xcount[x] * ycount[y] / total
            a = count[x][y] - F
            v += a * a / F
    return v

if __name__ == '__main__':
    m = 3
    n = 5
    array = [[1 for j in range(m)] for i in range(n)]
    array[1][1] = 2
    array[2][0] = 4
    array[3][1] = 3
    print(array)
    print(chi2(array))
