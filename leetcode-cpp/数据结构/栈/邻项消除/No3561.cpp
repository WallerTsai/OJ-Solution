#include <bits/stdc++.h>
using namespace std;

class Solution {
    bool is_near(char a, char b) {
        int d = abs(a - b);
        return d == 1 || d == 25;
    }

public:
    string resultingString(string s) {
        int top = 0;
        for (char ch : s) {
            if (top > 0) {
                if (is_near(s[top - 1], ch)) {
                    --top;
                    continue;
                }
            }
            s[top++] = ch;
        }
        s.resize(top);
        return s;
    }
};
