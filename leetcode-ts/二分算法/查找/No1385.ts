function findTheDistanceValue(arr1: number[], arr2: number[], d: number): number {
    arr2.sort((a, b) => a - b);

    const bisectLeft = (nums: number[], target: number): number => {
        let lo = 0, hi = nums.length;

        while (lo < hi) {
            const mid = (lo + hi) >> 1;
            if (nums[mid] < target) lo = mid + 1;
            else hi = mid;
        }

        return lo;
    }

    let ans = 0;
    for (const x of arr1) {
        const i = bisectLeft(arr2, x - d);
        if (i === arr2.length || arr2[i] > x + d) ans++;
    }

    return ans;

};