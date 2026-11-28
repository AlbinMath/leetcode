
var isSubstringPresent = function(s) {
    const reversed = s.split("").reverse().join("");

    const seen = new Set();

    for (let i = 0; i < reversed.length - 1; i++) {
        seen.add(reversed.substring(i, i + 2));
    }

    for (let i = 0; i < s.length - 1; i++) {
        const sub = s.substring(i, i + 2);

        if (seen.has(sub)) {
            return true;
        }
    }

    return false;
};

