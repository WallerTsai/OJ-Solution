#include <bits/stdc++.h>
using namespace std;

class Solution {
public:
    int minOperations(vector<int>& nums) {
        int n = nums.size();
        int start = find(nums.begin(), nums.end(), 0) - nums.begin();

        bool inc = true, dec = true;
        for (int i = 0; i < n; i++) {
            int x = nums[(start + i) % n];

            if (x != i) inc = false;
            if (x != (n - i) % n) dec = false;

            if (!inc && !dec) return -1;
        };

        return inc ? min(start, n - start + 2) : min(start + 2, n - start);
    };
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    string line;
    vector<int> nums;
    while (getline(cin, line)) {
        for (char& c : line) {
            if (c == '[' || c == ']' || c == ',') c = ' ';
        }
        stringstream ss(line);
        int x;
        while (ss >> x) nums.push_back(x);
    }

    Solution sol;
    cout << sol.minOperations(nums) << '\n';
    return 0;
}
