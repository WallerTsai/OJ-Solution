#include <bits/stdc++.h>
using namespace std;


class Solution {
public:
    int longestMonotonicSubarray(vector<int>& nums) {
        int ans = 1, i = 0, n = nums.size();

        while (i < n - 1) {
            if (nums[i] == nums[i + 1]) {
                i++;
                continue;
            }

            int j = i;
            bool is_inc = nums[i] < nums[i + 1];
            i += 2;
        
            while (
                i < n &&
                nums[i - 1] != nums[i] &&
                (nums[i - 1] < nums[i]) == is_inc
            ) i++;
            
            ans = max(ans, i - j);
            i--;
        
        }

        return ans;
    }
};