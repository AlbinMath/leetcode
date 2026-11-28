var numberOfWays = function(s, t, k) {
    const MOD = 1000000007n;
    const n = s.length;
    function buildLPS(pattern) {
        const m = pattern.length;
        const lps = new Array(m).fill(0);
        let len = 0;
        let i = 1;
        while (i < m) {
            if (pattern[i] === pattern[len]) {
                len++;
                lps[i] = len;
                i++;
            } else if (len > 0) {
                len = lps[len - 1];
            } else {
                lps[i] = 0;
                i++;
            }
        }
        return lps;
    }
    const lps = buildLPS(t);
    let count0 = 0n;
    let count1 = 0n;
    const doubled = s + s;
    let j = 0;
    for (let i = 0; i < 2 * n - 1; i++) {
        while (j > 0 && doubled[i] !== t[j]) {
            j = lps[j - 1];
        }
        if (doubled[i] === t[j]) {
            j++;
        }
        if (j === n) {
            let start = i - n + 1;
            if (start < n) {
                if (start === 0) {
                    count0++;
                } else {
                    count1++;
                }
            }
            j = lps[j - 1];
        }
    }
    function multiply(A, B) {
        const C = [
            [0n, 0n],
            [0n, 0n]
        ];
        for (let i = 0; i < 2; i++) {
            for (let j = 0; j < 2; j++) {
                for (let p = 0; p < 2; p++) {
                    C[i][j] =
                        (C[i][j] + A[i][p] * B[p][j]) % MOD;
                }
            }
        }
        return C;
    }
    function matrixPower(matrix, power) {
        let result = [
            [1n, 0n],
            [0n, 1n]
        ];
        while (power > 0) {
            if (power % 2n === 1n) {
                result = multiply(result, matrix);
            }
            matrix = multiply(matrix, matrix);
            power /= 2n;
        }
        return result;
    }
    const N = BigInt(n);
    const matrix = [
        [0n, N - 1n],
        [1n, N - 2n]
    ];
    const powered = matrixPower(matrix, BigInt(k));
    const dp0 = powered[0][0];
    const dp1 = powered[1][0];
    const answer =
        (dp0 * count0 + dp1 * count1) % MOD;
    return Number(answer);
};

