function minimumSumSubarray(nums: number[], l: number, r: number): number {
    const n = nums.length;
    let ans = Infinity;

    for (let i = 0; i <= n - l; i++) {
        let cur = 0;
        for (let j = i; j < Math.min(n, i + r); j++) {
            cur += nums[j];
            if (cur > 0 && j - i + 1 >= l) ans = Math.min(ans, cur);
        }
    }

    return ans === Infinity ? -1 : ans;

};