function numOfSubarrays(arr: number[]): number {
    const MOD = 1_000_000_007;
    const n = arr.length;

    let pre = 0, odd = 0;
    for (const x of arr) {
        pre += x;
        if (pre & 1) odd++;
    }

    return odd * (n - odd + 1) % MOD
};