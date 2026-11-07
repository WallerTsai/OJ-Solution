function assignTasks(servers: number[], tasks: number[]): number[] {
    const idle = new MinPriorityQueue<[number, number]>({
        compare: (a, b) => (a[0] !== b[0] ? a[0] - b[0] : a[1] - b[1]),
    })

    const busy = new MinPriorityQueue<[number, number]>({
        compare: (a, b) => a[0] - b[0],
    })

    for (let i = 0; i < servers.length; i++) {
        idle.enqueue([servers[i], i])
    }

    const n = tasks.length;
    const res = new Array(n).fill(-1);
    let cur = 0;

    for (let i = 0; i < n; i++) {
        cur = Math.max(cur, i);

        while (!busy.isEmpty() && busy.front()[0] <= cur) {
            const [, id] = busy.dequeue();;
            idle.enqueue([servers[id], id]);
        }

        if (idle.isEmpty()) {
            cur = busy.front()[0];
            while (!busy.isEmpty() && busy.front()[0] <= cur) {
                const [, id] = busy.dequeue();
                idle.enqueue([servers[id], id]);
            }
        }

        const [, id] = idle.dequeue();
        busy.enqueue([cur + tasks[i], id]);
        res[i] = id;

    }

    return res;

};