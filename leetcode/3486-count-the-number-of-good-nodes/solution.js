
var countGoodNodes = function(edges) {
    const n = edges.length + 1;
    const adj = Array.from({ length: n }, () => []);

    for (const [u, v] of edges) {
        adj[u].push(v);
        adj[v].push(u);
    }

    const parent = new Array(n).fill(-1);
    const order = [0];
    parent[0] = -2;

    for (let i = 0; i < order.length; i++) {
        const node = order[i];

        for (const nei of adj[node]) {
            if (nei === parent[node]) continue;

            parent[nei] = node;
            order.push(nei);
        }
    }

    const subtreeSize = new Array(n).fill(1);
    let goodNodes = 0;

    for (let i = n - 1; i >= 0; i--) {
        const node = order[i];

        let expectedSize = -1;
        let isGood = true;

        for (const child of adj[node]) {
            if (parent[child] !== node) continue;

            const childSize = subtreeSize[child];

            if (expectedSize === -1) {
                expectedSize = childSize;
            } else if (childSize !== expectedSize) {
                isGood = false;
            }

            subtreeSize[node] += childSize;
        }

        if (isGood) {
            goodNodes++;
        }
    }

    return goodNodes;
};

