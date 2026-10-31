function minMoves(nums: number[]): number {
    return nums.reduce((a, b) => a + b, 0) - Math.min(...nums) * nums.length;
};