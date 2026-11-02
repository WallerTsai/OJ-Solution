#include <bits/stdc++.h>
using namespace std;


class Solution {
public:
    int minMoves2(vector<int>& nums) {
        int n = nums.size();
        ranges::nth_element(nums, nums.begin() + n / 2);
        int mid = nums[n / 2];

        int ans = 0;
        for (int x : nums) ans += abs(x - mid);

        return ans;
    }
};

class Solution {
public:
    int minMoves2(vector<int>& nums) {
        int n = nums.size();
        ranges::sort(nums);
        int mid = nums[n/2];

        int ans = 0;
        for (auto num : nums) {
            ans += abs(num - mid);
        }
        return ans;
    }
};