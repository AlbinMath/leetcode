
var minInversions = function(words, target) {
    const n = words.length;
    const pos = new Array(n);

    for (let i = 0; i < n; i++) {
        pos[target[i]] = i;
    }

    function createNode() {
        return {
            children: new Array(10).fill(null),
            terminal: -1
        };
    }

    const root = createNode();

    for (let i = 0; i < n; i++) {
        let node = root;

        for (const ch of words[i]) {
            const c = ch.charCodeAt(0) - 97;

            if (node.children[c] === null) {
                node.children[c] = createNode();
            }

            node = node.children[c];
        }

        node.terminal = i;
    }

    let answer = 0;

    function countGreater(A, B) {
        let j = 0;
        let count = 0;

        for (const b of B) {
            while (j < A.length && A[j] <= b) {
                j++;
            }

            count += A.length - j;
        }

        return count;
    }

    function lowerBound(arr, x) {
        let left = 0;
        let right = arr.length;

        while (left < right) {
            const mid = (left + right) >> 1;

            if (arr[mid] < x) {
                left = mid + 1;
            } else {
                right = mid;
            }
        }

        return left;
    }

    function dfs(node) {
        const lists = [];

        for (const child of node.children) {
            if (child !== null) {
                lists.push(dfs(child));
            }
        }

        const m = lists.length;

        // Bitmask DP for optimal child ordering.
        if (m > 1) {
            const cost = Array.from(
                { length: m },
                () => new Array(m).fill(0)
            );

            for (let i = 0; i < m; i++) {
                for (let j = 0; j < m; j++) {
                    if (i !== j) {
                        cost[i][j] = countGreater(
                            lists[i],
                            lists[j]
                        );
                    }
                }
            }

            const size = 1 << m;
            const dp = new Array(size).fill(Infinity);

            dp[0] = 0;

            for (let mask = 0; mask < size; mask++) {
                if (dp[mask] === Infinity) continue;

                for (let j = 0; j < m; j++) {
                    if (mask & (1 << j)) continue;

                    let added = 0;

                    for (let i = 0; i < m; i++) {
                        if (mask & (1 << i)) {
                            added += cost[i][j];
                        }
                    }

                    const nextMask = mask | (1 << j);

                    dp[nextMask] = Math.min(
                        dp[nextMask],
                        dp[mask] + added
                    );
                }
            }

            answer += dp[size - 1];
        }
        const merged = [];

        for (const list of lists) {
            for (const value of list) {
                merged.push(value);
            }
        }

        merged.sort((a, b) => a - b);
        if (node.terminal !== -1) {
            const p = pos[node.terminal];

            answer += lowerBound(merged, p);

            merged.push(p);
            merged.sort((a, b) => a - b);
        }

        return merged;
    }

    dfs(root);

    return answer;
};

