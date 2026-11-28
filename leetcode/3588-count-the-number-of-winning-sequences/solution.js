
var countWinningSequences = function(s) {
    const MOD = 1000000007;
    const n = s.length;

    const moves = {
        'F': 0,
        'W': 1,
        'E': 2
    };

    function getScore(bob, alice) {
        if (bob === alice) return 0;

        return (bob - alice + 3) % 3 === 1 ? 1 : -1;
    }

    let dp = Array.from(
        { length: 3 },
        () => new Int32Array(2 * n + 1)
    );

    const aliceFirst = moves[s[0]];

    for (let bob = 0; bob < 3; bob++) {
        const diff = getScore(bob, aliceFirst);
        dp[bob][diff + n] = 1;
    }

    for (let i = 1; i < n; i++) {
        const next = Array.from(
            { length: 3 },
            () => new Int32Array(2 * n + 1)
        );

        const alice = moves[s[i]];

        for (let last = 0; last < 3; last++) {
            for (let diff = -i; diff <= i; diff++) {
                const count = dp[last][diff + n];

                if (count === 0) continue;

                for (let curr = 0; curr < 3; curr++) {
                    if (curr === last) continue;

                    const change = getScore(curr, alice);
                    const newDiff = diff + change;

                    const index = newDiff + n;

                    next[curr][index] =
                        (next[curr][index] + count) % MOD;
                }
            }
        }

        dp = next;
    }

    let answer = 0;

    for (let move = 0; move < 3; move++) {
        for (let diff = 1; diff <= n; diff++) {
            answer = (answer + dp[move][diff + n]) % MOD;
        }
    }

    return answer;
};

