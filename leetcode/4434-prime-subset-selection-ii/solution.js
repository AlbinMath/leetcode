var maxPrimeSubset = function(n, s) {
    const limit = Math.min(n, s);
    if (limit < 2) return [];

    const isPrime = new Uint8Array(limit + 1);
    isPrime.fill(1, 2);
    for (let i = 2; i * i <= limit; i++) {
        if (isPrime[i]) {
            for (let j = i * i; j <= limit; j += i) {
                isPrime[j] = 0;
            }
        }
    }

    const primes = [];
    for (let p = 2; p <= limit; p++) {
        if (isPrime[p]) primes.push(p);
    }

    const k = primes.length;
    const INF = 10000;

    const stride = s + 1;
    const dp = new Int16Array((k + 1) * stride);
    dp.fill(INF);
    dp[k * stride + 0] = 0;

    for (let i = k - 1; i >= 0; i--) {
        const p = primes[i];
        const curRow = i * stride;
        const nextRow = (i + 1) * stride;

        for (let rem = 0; rem <= s; rem++) {
            let best = dp[nextRow + rem];
            if (rem >= p && dp[nextRow + (rem - p)] + 1 < best) {
                best = dp[nextRow + (rem - p)] + 1;
            }
            dp[curRow + rem] = best;
        }
    }

    let bestSum = 0;
    for (let sum = s; sum >= 2; sum--) {
        if (dp[sum] < INF) {
            bestSum = sum;
            break;
        }
    }

    if (bestSum === 0) return [];

    const result = [];
    let rem = bestSum;
    for (let i = 0; i < k && rem > 0; i++) {
        const p = primes[i];
        const curRow = i * stride;
        const nextRow = (i + 1) * stride;
        if (rem >= p && dp[nextRow + (rem - p)] + 1 === dp[curRow + rem]) {
            result.push(p);
            rem -= p;
        }
    }

    return result;
};
