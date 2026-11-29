var maxPrimes = function(n, s) {
    if (n < 2 || s < 2) return [];

    const isPrime = new Uint8Array(n + 1);
    isPrime.fill(1, 2);

    for (let i = 2; i * i <= n; i++) {
        if (isPrime[i]) {
            for (let j = i * i; j <= n; j += i) {
                isPrime[j] = 0;
            }
        }
    }

    const result = [];
    let currentSum = 0;

    for (let p = 2; p <= n; p++) {
        if (isPrime[p]) {
            if (currentSum + p > s) break;
            currentSum += p;
            result.push(p);
        }
    }

    return result;
};
