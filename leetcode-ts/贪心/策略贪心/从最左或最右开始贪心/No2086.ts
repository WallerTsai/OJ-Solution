function minimumBuckets(hamsters: string): number {
    const n = hamsters.length;
    let ans = 0;

    for (let i = 0; i < n; i++) {
        if (hamsters[i] !== 'H') continue;

        if (i < n - 1 && hamsters[i + 1] === '.') {
            ans += 1;
            i += 2;
        } else if (i > 0 && hamsters[i - 1] === '.') {
            ans += 1;
        } else {
            return -1;
        }
    }

    return ans;

};
