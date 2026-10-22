#include <vector>
#include <numeric>
class Solution {
public:
    int smallestBalancedIndex(vector<int>& nums) {
        long long sum = reduce(nums.begin(), nums.end() - 1, 0LL);
        long long mul = 1;
        for (int i = nums.size() - 1; i > 0; i--){
            // 单调性, 如果两函数相交有且只有一个交点
            if (sum == mul) return i;
            sum -= nums[i - 1];
            // 提前退出
            // 如果 mul * nums[i] > sum[i-1]，那么继续向左遍历，mul 越来越大（或者不变），sum 越来越小，不可能找到答案
            // 为避免乘法溢出，改成等价的除法
            if (mul > sum / nums[i]) break;

            mul *= nums[i];
        }
        return -1;
    }
};

# 别的大佬
using ll = long long;
using lll = __int128_t;
class Solution {
public:
    int smallestBalancedIndex(vector<int>& nums) {
        int n = nums.size();
        ll sum = accumulate(nums.begin(), nums.end(), 0ll);
        lll prod = 1;
        int res = -1;
        for (int i = n - 1; i > -1; i--) {
            sum -= nums[i];
            if (sum < prod) {
                break;
            }
            if (sum == prod) {
                res = i;
            }
            prod *= nums[i];
        }
        return res;
    }
};