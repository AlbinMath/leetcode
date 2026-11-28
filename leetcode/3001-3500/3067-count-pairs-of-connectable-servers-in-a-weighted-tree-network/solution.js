var countPairsOfConnectableServers = function(edges, signalSpeed) {
    const n = edges.length + 1;
    const adj = Array.from({ length: n }, () => []);
    for (const [u, v, weight] of edges) {
        adj[u].push([v, weight]);
        adj[v].push([u, weight]);
    }
    const answer = new Array(n).fill(0);
    for (let center = 0; center < n; center++) {
        let total = 0;
        let pairs = 0;
        for (const [neighbor, weight] of adj[center]) {
            let branchCount = 0;
            function dfs(node, parent, distance) {
                if (distance % signalSpeed === 0) {
                    branchCount++;
                }
                for (const [next, nextWeight] of adj[node]) {
                    if (next === parent) continue;
                    dfs(
                        next,
                        node,
                        distance + nextWeight
                    );
                }
            }
            dfs(neighbor, center, weight);
            pairs += total * branchCount;
            total += branchCount;
        }
        answer[center] = pairs;
    }
    return answer;
};

