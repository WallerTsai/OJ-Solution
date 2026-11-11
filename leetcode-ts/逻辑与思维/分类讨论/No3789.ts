function minimumCost(cost1: number, cost2: number, costBoth: number, need1: number, need2: number): number {
    const a1 = need1 * cost1 + need2 * cost2;
    const a2 = need1 * costBoth + Math.max(0, need2 - need1) * cost2;
    const a3 = need2 * costBoth + Math.max(0, need1 - need2) * cost1;

    return Math.min(a1, a2, a3);
};