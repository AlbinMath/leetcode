
var minRotations = function(n, s) {
    const dist = (a, b) => {
        const diff = Math.abs(a - b);
        return Math.min(diff, 10 - diff);
    };

    const prefix = new Array(n + 1).fill(0);

    for (let i = 0; i < n; i++) {
        const digit = Number(s[i]);

        if (i === 0) {
            prefix[i + 1] = dist(0, digit);
        } else {
            prefix[i + 1] =
                prefix[i] + dist(Number(s[i - 1]), digit);
        }
    }

    const suffix = new Array(n + 1).fill(0);

    for (let i = n - 2; i >= 0; i--) {
        suffix[i] =
            suffix[i + 1] +
            dist(Number(s[i]), Number(s[i + 1]));
    }

    let answer = prefix[n];

    for (let k = 0; k < n; k++) {
        const previous = k === 0 ? 0 : Number(s[k - 1]);
        const last = Number(s[n - 1]);

        const cost =
            prefix[k] +
            dist(previous, last) +
            suffix[k];

        answer = Math.min(answer, cost);
    }

    return answer;
};

