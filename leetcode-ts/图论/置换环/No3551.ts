function minSwaps(nums: number[]): number {
    const n = nums.length;
    const order = new Array<number>(n);
    const digitSums = new Array<number>(n);

    for (let i = 0; i < n; i++) {
        order[i] = i

        let x = nums[i];
        let sum = 0;
        while (x > 0){
            sum += x % 10;
            x = Math.floor(x / 10);
        }
        digitSums[i] = sum;
    };

    order.sort(
        (a, b) => digitSums[a] - digitSums[b] || nums[a] - nums[b]
    );

    let  ans = 0;

    for (let i = 0; i < n; i++) {
        while (order[i] !== i) {
            const j = order[i];
            order[i] = order[j];
            order[j] = j;

            ans++;
        }
    }

    return ans;

};


class UnionFind {
    parent: number[];
    count: number;

    constructor(n: number) {
        this.parent = Array.from({ length: n }, (_, i) => i);
        this.count = n;
    };

    find(x: number): number {
        if (this.parent[x] !== x) {
            this.parent[x] = this.find(this.parent[x]);
        }
        return this.parent[x];
    };

    isSame(x: number, y: number): boolean {
        return this.find(x) === this.find(y);
    };

    merge(from: number, to: number): boolean {
        const x = this.find(from);
        const y = this.find(to);

        if (x === y) {
            return false;
        }

        this.parent[x] = y;
        this.count--;
        return true;
    };
};

function minSwaps(nums: number[]): number {
    const n = nums.length;
    const uf = new UnionFind(n);

    const digitSums = nums.map(x => {
        let sum = 0;
        while (x > 0) {
            sum += x % 10;
            x = Math.floor(x / 10);
        }
        return sum;
    });

    const order = Array.from({ length: n }, (_, i) => i).sort(
        (a, b) => digitSums[a] - digitSums[b] || nums[a] - nums[b]
    );

    for (let i = 0; i < n; i++) {
        uf.merge(i, order[i]);
    };

    return n - uf.count;
};
