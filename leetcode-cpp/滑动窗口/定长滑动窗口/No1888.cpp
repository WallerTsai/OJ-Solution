#include <bits/stdc++.h>
using namespace std;


class Solution {
public:
    int minFlips(string s) {
        int n = s.size();
        int ans = n, cnt = 0, left = 0;

        for (int i = 0; i < n * 2 - 1; i++) {
            if ((s[i % n] - '0') != i % 2) cnt++;
            
            left = i - n + 1;
            if (left < 0) continue;

            ans = min({ans, cnt, n - cnt});

            if ((s[left] - '0') != left % 2) cnt--;
        }

        return ans;
    }
};