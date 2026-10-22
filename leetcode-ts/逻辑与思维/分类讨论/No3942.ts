function minOperations(nums: number[]): number {
    const n = nums.length;
    const start = nums.indexOf(0);

    let inc = true;
    let dec = true;

    for (let i = 0; i < n; i++) {
        const x = nums[(start + i) % n];

        if (x !== i) inc = false;
        if (x !== (n - i) % n) dec = false;

        if (!inc && !dec) return -1;
    };

    return inc ? Math.min(start, n - start + 2) : Math.min(start + 2, n - start);

};