
var maxKDivisibleComponents = function(n, edges, values, k) {
    const adj = Array.from({ length: n }, () => []);

    for (const [u, v] of edges) {
        adj[u].push(v);
        adj[v].push(u);
    }

    const parent = new Int32Array(n).fill(-1);
    const order = [0];

    parent[0] = -2; 

    for (let i = 0; i < order.length; i++) {
        const node = order[i];

        for (const neighbor of adj[node]) {
            if (neighbor === parent[node]) {
                continue;
            }

            parent[neighbor] = node;
            order.push(neighbor);
        }
    }

    const remainder = values.map(value => value % k);

    let components = 0;

    for (let i = order.length - 1; i >= 0; i--) {
        const node = order[i];

        if (remainder[node] === 0) {
            components++;
        }

        if (parent[node] >= 0) {
            const p = parent[node];

            remainder[p] =
                (remainder[p] + remainder[node]) % k;
        }
    }

    return components;
};

