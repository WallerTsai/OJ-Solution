function matchReplacement(s: string, sub: string, mappings: string[][]): boolean {
    const d = new Map<string, Set<string>>();
    for (const x of mappings) {
        if (!d.has(x[0])) {
            d.set(x[0], new Set<string>());
        }

        d.get(x[0])!.add(x[1]);
    }

    const n = s.length;
    const m = sub.length;

    for (let i = 0; i < n - m + 1; i++) {
        for (let j = 0; j < m; j++) {
            if (s[i + j] !== sub[j] && !d.get(sub[j])?.has(s[i + j])) {
                break;
            }
            if (j === m - 1) {
                return true;
            }
        }
    }

    return false
};



