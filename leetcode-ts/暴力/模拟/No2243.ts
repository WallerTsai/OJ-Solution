function digitSum(s: string, k: number): string {
    while (s.length > k) {
        let t = '';
        for (let i = 0; i < s.length; i += k) {
            let total = 0;
            const end = Math.min(i + k, s.length);
            for (let j = i; j < end; j++) {
                total += s.charCodeAt(j) - 48;
            }
            t += total.toString();
        }
        s = t;
    }
    return s
};
