
function createGrid(m: number, n: number): string[] {
        const a = '.'.repeat(n);
        const b = '#'.repeat(n - 1) + '.';
        return [a, ...Array.from({ length: m - 1 }, () => b)];
};
