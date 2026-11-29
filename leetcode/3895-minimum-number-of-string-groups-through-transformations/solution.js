var minimumGroups = function(words) {
    function minRotation(s) {
        const n = s.length;

        if (n <= 1) return s;

        const doubled = s + s;

        let i = 0, j = 1, k = 0;

        while (i < n && j < n && k < n) {
            const a = doubled.charCodeAt(i + k);
            const b = doubled.charCodeAt(j + k);

            if (a === b) {
                k++;
            } else if (a > b) {
                i += k + 1;
                if (i <= j) i = j + 1;
                k = 0;
            } else {
                j += k + 1;
                if (j <= i) j = i + 1;
                k = 0;
            }
        }

        const start = Math.min(i, j);
        return doubled.substring(start, start + n);
    }

    const groups = new Set();

    for (const word of words) {
        let even = "";
        let odd = "";

        for (let i = 0; i < word.length; i++) {
            if (i % 2 === 0) {
                even += word[i];
            } else {
                odd += word[i];
            }
        }

        const key = JSON.stringify([
            minRotation(even),
            minRotation(odd)
        ]);

        groups.add(key);
    }

    return groups.size;
};
