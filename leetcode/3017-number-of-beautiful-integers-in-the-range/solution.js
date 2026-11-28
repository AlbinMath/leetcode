var numberOfBeautifulIntegers = function(low, high, k) {

    function countUpTo(limit) {
        let digits = String(limit).split("").map(Number);
        let n = digits.length;
        let memo = new Map();

        function dp(pos, diff, rem, tight, started) {

            if (pos === n) {
                return started && diff === 0 && rem === 0 ? 1 : 0;
            }

            let key = `${pos},${diff},${rem},${tight},${started}`;

            if (memo.has(key)) {
                return memo.get(key);
            }

            let result = 0;
            let maxDigit = tight ? digits[pos] : 9;

            for (let d = 0; d <= maxDigit; d++) {

                let newTight = tight && d === maxDigit;

                if (!started && d === 0) {
                    result += dp(
                        pos + 1,
                        diff,
                        rem,
                        newTight,
                        false
                    );
                } else {

                    let newDiff = diff + (d % 2 === 0 ? 1 : -1);
                    let newRem = (rem * 10 + d) % k;

                    result += dp(
                        pos + 1,
                        newDiff,
                        newRem,
                        newTight,
                        true
                    );
                }
            }

            memo.set(key, result);
            return result;
        }

        return dp(0, 0, 0, true, false);
    }

    return countUpTo(high) - countUpTo(low - 1);
};
