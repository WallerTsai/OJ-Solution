function sortPermutation(nums: number[]): number {
    if (nums.every((x, i) => x === i)) return 0;
    
    const mx = nums.reduce((a, b) => (a > b ? a : b));
    const bit = (1 << (32 - Math.clz32(mx))) - 1;

    return nums.reduce((ans, x, i) => (i === x ? ans : ans & x), bit);
};


function sortPermutation(nums: number[]): number {
    let ans = -1;
    for(let i = 0; i < nums.length; i++) {
        if(nums[i] != i) {
            ans &= nums[i];
        }
    }
    return Math.max(ans, 0);
};