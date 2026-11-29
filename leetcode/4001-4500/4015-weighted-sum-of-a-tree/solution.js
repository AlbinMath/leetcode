
var weightedSum = function(parent, nums) {
    const n = parent.length;

    const children = Array.from({ length: n }, () => []);

    for (let i = 1; i < n; i++) {
        children[parent[i]].push(i);
    }

    const depth = Array(n).fill(0);
    const queue = [0];

    depth[0] = 1;

    let height = 1;
    let head = 0;

    while (head < queue.length) {
        const node = queue[head++];

        for (const child of children[node]) {
            depth[child] = depth[node] + 1;

            height = Math.max(height, depth[child]);

            queue.push(child);
        }
    }

    let result = 0;

    for (let i = 0; i < n; i++) {
        result += nums[i] * (height - depth[i] + 1);
    }

    return result;
};

