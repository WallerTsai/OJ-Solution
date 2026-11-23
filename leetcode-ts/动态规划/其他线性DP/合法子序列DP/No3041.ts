function maxSelectedElements(nums: number[]): number {
    nums.sort((a, b) => a - b);

    const d = new Map<number, number>();
    let ans = 0

    for (const x of nums) {
        const v1 = (d.get(x) ?? 0) + 1;
        d.set(x + 1, v1);
        
        const v2 = (d.get(x - 1) ?? 0) + 1;
        d.set(x, v2);

        ans = Math.max(ans, v1, v2);
    }

    return ans
};