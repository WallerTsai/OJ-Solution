function minMoves2(nums: number[]): number {
    nums.sort((a, b) => a - b);
    const mid = nums[nums.length >> 1];
    
    let ans = 0;
    for (const x of nums) ans += Math.abs(x - mid);
    return ans
};