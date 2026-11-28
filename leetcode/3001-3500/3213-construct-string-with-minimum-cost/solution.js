
var minimumCost = function(target, words, costs) {
    const n = target.length;
    const maxNodes = words.reduce(
        (sum, word) => sum + word.length, 1
    );

    const next = new Int32Array(maxNodes * 26);
    next.fill(-1);

    const fail = new Int32Array(maxNodes);
    const out = new Int32Array(maxNodes);
    const depth = new Int32Array(maxNodes);
    const terminalCost = new Float64Array(maxNodes);
    terminalCost.fill(Infinity);

    let nodes = 1;

    for (let i = 0; i < words.length; i++) {
        const word = words[i];
        let node = 0;

        for (let j = 0; j < word.length; j++) {
            const c = word.charCodeAt(j) - 97;
            const index = node * 26 + c;

            if (next[index] === -1) {
                next[index] = nodes;
                depth[nodes] = depth[node] + 1;
                nodes++;
            }

            node = next[index];
        }

        terminalCost[node] = Math.min(
            terminalCost[node],
            costs[i]
        );
    }

    const queue = new Int32Array(nodes);
    let head = 0;
    let tail = 0;

    for (let c = 0; c < 26; c++) {
        const child = next[c];

        if (child !== -1) {
            queue[tail++] = child;
        } else {
            next[c] = 0;
        }
    }

    while (head < tail) {
        const node = queue[head++];

        for (let c = 0; c < 26; c++) {
            const index = node * 26 + c;
            const child = next[index];

            if (child !== -1) {
                const f = fail[node];
                const failureNode = next[f * 26 + c];

                fail[child] = failureNode;

                out[child] =
                    terminalCost[failureNode] !== Infinity
                        ? failureNode
                        : out[failureNode];

                queue[tail++] = child;
            } else {
                next[index] = next[fail[node] * 26 + c];
            }
        }
    }

    const dp = new Float64Array(n + 1);
    dp.fill(Infinity);
    dp[0] = 0;

    let state = 0;

    for (let i = 0; i < n; i++) {
        const c = target.charCodeAt(i) - 97;

        state = next[state * 26 + c];

        const end = i + 1;

        let node = terminalCost[state] !== Infinity
            ? state
            : out[state];

        while (node !== 0) {
            const len = depth[node];
            const start = end - len;

            if (dp[start] !== Infinity) {
                dp[end] = Math.min(
                    dp[end],
                    dp[start] + terminalCost[node]
                );
            }

            node = out[node];
        }
    }

    return dp[n] === Infinity ? -1 : dp[n];
};

