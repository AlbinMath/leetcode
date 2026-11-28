
var findPermutationDifference = function(s, t) {
    const map = new Map();

    for (let i = 0; i < s.length; i++) {
        map.set(s[i], i);
    }

    let difference = 0;

    for (let i = 0; i < t.length; i++) {
        const originalIndex = map.get(t[i]);

        difference += Math.abs(originalIndex - i);
    }

    return difference;
};

