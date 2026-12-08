function minimumAverageDifference(nums: number[]): number {
    const n = nums.length;
    
    let suf = 0;
    for (const x of nums) suf += x;
    let pre = 0;
    
    let diff = Infinity;
    let ans = 0;

    for (let i = 0; i < n; i++) {
        pre += nums[i];
        suf -= nums[i];

        const temp = Math.abs(
            Math.floor(
                pre / (i + 1) - 
                (i < n - 1 ? Math.floor(suf / (n - i - 1)) : 0)
            )
        )

        if ( temp < diff) {
            diff = temp;
            ans = i;
        }

        if (diff === 0) break;
    }

    return ans
};
