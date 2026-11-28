var countSteppingNumbers = function(low, high) {
    const MOD = 1000000007n;

    function countUpTo(limit) {
        const digits = limit.split("").map(Number);
        const n = digits.length;
        const memo = new Map();

        function dp(pos, prev, tight, started) {
            if (pos === n) {
                return started ? 1n : 0n;
            }

            const key = `${pos},${prev},${tight},${started}`;

            if (memo.has(key)) {
                return memo.get(key);
            }

            let result = 0n;
            const maxDigit = tight ? digits[pos] : 9;

            for (let d = 0; d <= maxDigit; d++) {
                const newTight = tight && d === maxDigit;

                // Leading zeros
                if (!started && d === 0) {
                    result += dp(pos + 1, 10, newTight, false);
                }
                // First digit
                else if (!started) {
                    result += dp(pos + 1, d, newTight, true);
                }
                // Adjacent digits must differ by exactly 1
                else if (Math.abs(d - prev) === 1) {
                    result += dp(pos + 1, d, newTight, true);
                }

                result %= MOD;
            }

            memo.set(key, result);
            return result;
        }

        return dp(0, 10, true, false);
    }

    function decrement(str) {
        let arr = str.split("");
        let i = arr.length - 1;

        while (arr[i] === "0") {
            arr[i] = "9";
            i--;
        }

        arr[i] = String(Number(arr[i]) - 1);

        while (arr.length > 1 && arr[0] === "0") {
            arr.shift();
        }

        return arr.join("");
    }

    const belowLow = decrement(low);

    const result = (countUpTo(high) - countUpTo(belowLow) + MOD) % MOD;

    return Number(result);
};
