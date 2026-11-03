function minFlips(s: string): number {
    const n = s.length;
    let ans = n, cnt = 0;

    for (let i = 0; i < n * 2 - 1; i++) {
        if (Number(s[i % n]) !== i % 2) cnt++;

        const left = i - n + 1;
        if (left < 0) continue;

        ans = Math.min(ans, cnt , n - cnt);
        if (Number(s[left]) !== left % 2) cnt--;
    }

    return ans;
};