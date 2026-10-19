function targetIndices(nums: number[], target: number): number[] {
    let cnt1 = 0;
    let cnt2 = 0;

    for (const x of nums) {
        if (x < target) cnt1++;
        else if (x ===target) cnt2++;
    };

    return Array.from({ length: cnt2}, (_, i) => cnt1 + i);
};
