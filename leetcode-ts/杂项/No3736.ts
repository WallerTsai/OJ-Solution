function minMoves(nums: number[]): number {
    const n = nums.length;
    let sum = 0;
    let mx = 0;
    for (const x of nums) {
        if (x > mx) mx = x;
        sum += x;
    }

    return mx * n - sum;
};