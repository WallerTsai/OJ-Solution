function arrayChange(nums: number[], operations: number[][]): number[] {
    const mapping = new Map<number, number>();
    

    for (let x of operations.reverse()) {
        console.log(x)
        const [u, v] = x;
        mapping.set(u, mapping.has(v) ? mapping.get(v)! : v);
    }

    for (let i = 0; i < nums.length; i++) {
        if (mapping.has(nums[i])) nums[i] = mapping.get(nums[i])!;
    }

    return nums

};
