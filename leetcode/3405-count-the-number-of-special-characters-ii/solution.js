
var numberOfSpecialChars = function(word) {
    const firstUpper = new Array(26).fill(Infinity);
    const lastLower = new Array(26).fill(-1);

    for (let i = 0; i < word.length; i++) {
        const ch = word[i];

        if (ch >= 'a' && ch <= 'z') {
            const index = ch.charCodeAt(0) - 97;
            lastLower[index] = i;
        } else {
            const index = ch.charCodeAt(0) - 65;
            firstUpper[index] = Math.min(firstUpper[index], i);
        }
    }
    let count = 0;

    for (let i = 0; i < 26; i++) {
        if (lastLower[i] !== -1 &&
            firstUpper[i] !== Infinity &&
            lastLower[i] < firstUpper[i]) {
            count++;
        }
    }

    return count;
};

