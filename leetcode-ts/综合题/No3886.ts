function sortableIntegers(nums: number[]): number {
    
    const n = nums.length;
    const sortedNums = nums.slice().sort((a, b) => a - b);

    const check = (k: number): boolean => {
        for (let i = 0; i < n; i += k) {
            let s = nums.slice(i, i + k);
            const t = sortedNums.slice(i, i + k);

            let idx = -1;
            let cnt = 0;
            for (let j = 0; j < k - 1; j++) {
                if (s[j] > s[j + 1]) {
                    idx = j;
                    cnt ++;
                };
            };

            if (cnt > 1) return false;
            if (cnt === 1) {
                s = s.slice(idx + 1).concat(s.slice(0, idx + 1));
            };

            for (let j = 0; j < k; j++) {
                if (s[j] !== t[j]) return false; 
            };

        };

        return true;
    };

    let ans = 0;
    const sqrtN = Math.floor(Math.sqrt(n));
    for (let k = 1; k <= sqrtN; k++) {
        if (n % k === 0) {
            if (check(k)) ans += k;
            const g = Math.floor(n / k);
            if (k * k < n && check(g)) ans += g;
        };
    };

    return ans;

};

