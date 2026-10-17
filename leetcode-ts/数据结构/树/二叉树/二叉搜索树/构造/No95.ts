
// Definition for a binary tree node.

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

function generateTrees(n: number): Array<TreeNode | null> {
    const memo = new Map<string, Array<TreeNode | null>>()

    function dfs(left: number, right: number): Array<TreeNode | null> {
        if (left >= right) return [null]

        const key = `${left},${right}`
        const cached = memo.get(key)
        if (cached !== undefined) return cached

        const res: Array<TreeNode | null> = [];

        for (let i = left; i < right; i++) {
            const leftList = dfs(left, i)
            const rightList = dfs(i + 1, right)

            for (const l of leftList) {
                for (const r of rightList) {
                    res.push(new TreeNode(i, l, r))
                }
            }
        }

        memo.set(key, res)
        return res
    }

    return dfs(1, n + 1)
};