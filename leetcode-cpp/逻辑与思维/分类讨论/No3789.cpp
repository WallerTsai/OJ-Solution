#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    long long minimumCost(int cost1, int cost2, int costBoth, int need1, int need2) {
        long long a1 = 1LL * need1 * cost1 + 1LL * need2 * cost2;
        long long a2 = 1LL * need1 * costBoth + 1LL * max(0, need2 - need1) * cost2;
        long long a3 = 1LL * need2 * costBoth + 1LL * max(0, need1 - need2) * cost1;
        return min({a1, a2, a3});
    }
};