
class TreeNode {
    val: number
    left: TreeNode | null
    right: TreeNode | null
    constructor(val?: number, left?: TreeNode | null, right?: TreeNode | null) {
        this.val = (val===undefined ? 0 : val)
        this.left = (left===undefined ? null : left)
        this.right = (right===undefined ? null : right)
    }
}

function minimumOperations(root: TreeNode | null): number {
    if (root === null) return 0;
    let ans = 0;
    let q: TreeNode[] = [root];

    while (q.length > 0) {
        const nums: number[] = [];
        const nxq: TreeNode[] = [];

        for (const node of q) {
            nums.push(node.val);

            if (node.left !== null) {
                nxq.push(node.left);
            };
            if (node.right !== null) {
                nxq.push(node.right);
            };
        };

        const n = nums.length;
        const order = Array.from({length: n}, (_, i) => i).sort(
            (a, b) => nums[a] - nums[b]
        );

        for (let i = 0; i < n; i++) {
            while (order[i] !== i) {
                const j = order[i];
                order[i] = order[j];
                order[j] = j;

                ans++;
            };
        };

        q = nxq;

    };
    
    return ans;
};