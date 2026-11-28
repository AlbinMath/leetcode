
var minimumPossibleSum = function(n, target) {
    const MOD = 1000000007n;

    let N = BigInt(n);
    let T = BigInt(target);

    let m = N < T / 2n ? N : T / 2n;

    let sum1 = (m * (m + 1n)) / 2n;

    let remaining = N - m;

    let sum2 = remaining * (2n * T + remaining - 1n) / 2n;

    return Number((sum1 + sum2) % MOD);
};

