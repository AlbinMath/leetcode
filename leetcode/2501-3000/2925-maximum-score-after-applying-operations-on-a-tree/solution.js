
var maximumScoreAfterOperations = function(edges, values) {
    const n = values.length;

    const adj = Array.from({ length: n }, () => []);

    for (const [u, v] of edges) {
        adj[u].push(v);
        adj[v].push(u);
    }

    const parent = new Array(n).fill(-1);
    const order = [0];

    for (let i = 0; i < order.length; i++) {
        const node = order[i];

        for (const nei of adj[node]) {
            if (nei === parent[node]) continue;

            parent[nei] = node;
            order.push(nei);
        }
    }

    const dp = new Array(n).fill(0);
    const childSum = new Array(n).fill(0);
    const childCount = new Array(n).fill(0);

    for (let node = 1; node < n; node++) {
        childCount[parent[node]]++;
    }

    let totalSum = 0;

    for (const value of values) {
        totalSum += value;
    }

    for (let i = n - 1; i >= 0; i--) {
        const node = order[i];

        if (childCount[node] === 0) {
            dp[node] = values[node];
        } else {
            dp[node] = Math.min(
                values[node],
                childSum[node]
            );
        }
        if (parent[node] !== -1) {
            childSum[parent[node]] += dp[node];
        }
    }

    return totalSum - dp[0];
};

