function longestMonotonicSubarray(nums: number[]): number {
    let ans = 1, i = 0;
    const n = nums.length;

    while (i < n - 1) {
        if (nums[i] === nums[i + 1]) {
            i++;
            continue;
        }

        const j = i;
        const isInc = nums[i] < nums[i + 1];
        i += 2

        while (
            i < n &&
            nums[i - 1] != nums[i] &&
            (nums[i - 1] < nums[i]) === isInc
        ) {
            i++;
        }

        ans = Math.max(ans, i - j);
        i--;

    }

    return ans;
};