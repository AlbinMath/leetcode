
var numberOfPowerfulInt = function(start, finish, limit, s) {
    const suffix = BigInt(s);
    const power = 10n ** BigInt(s.length);
    function countUpTo(x) {
        x = BigInt(x);

        if (x < suffix) {
            return 0n;
        }

        const P = ((x - suffix) / power).toString();

        const memo = new Map();

        function dfs(pos, tight) {
            if (pos === P.length) {
                return 1n;
            }

            const key = `${pos}-${tight}`;

            if (memo.has(key)) {
                return memo.get(key);
            }

            const currentDigit = Number(P[pos]);

            const maxDigit = tight
                ? Math.min(limit, currentDigit)
                : limit;

            let count = 0n;

            for (let digit = 0; digit <= maxDigit; digit++) {
                const newTight = tight && digit === currentDigit;

                count += dfs(pos + 1, newTight);
            }

            memo.set(key, count);
            return count;
        }

        return dfs(0, true);
    }

    return Number(
        countUpTo(finish) - countUpTo(BigInt(start) - 1n)
    );
};

