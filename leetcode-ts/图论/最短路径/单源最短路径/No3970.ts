function shortestPath(n: number, edges: number[][], labels: string, k: number): number {
    const g: [number, number][][] = Array.from({ length: n}, () => []);
    for (const [u, v, w] of edges) g[u].push([v, w]);

    const mn = new Array(n).fill(k + 1);
    const hq = new MinPriorityQueue<[number, number, number]>({
        compare: (a, b) => a[0] - b[0],
    });

    hq.enqueue([0, 1, 0]);

    while (!hq.isEmpty()) {
        const [d, cnt, u] = hq.dequeue();

        if (u === n - 1) return d;
        if (cnt >= mn[u]) continue;
        mn[u] = cnt;

        for (const [v, w] of g[u]) {
            const nxCnt = labels[v] !== labels[u] ? 1: cnt + 1;
            if (nxCnt < mn[v]) hq.enqueue([d + w, nxCnt, v]);
        }
    }

    return -1;

};
