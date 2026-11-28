
var isValid = function(word) {
    if (word.length < 3) {
        return false;
    }

    let hasVowel = false;
    let hasConsonant = false;

    for (const ch of word) {
        const isLetter = /^[a-zA-Z]$/.test(ch);
        const isDigit = /^[0-9]$/.test(ch);
        if (!isLetter && !isDigit) {
            return false;
        }

        if (isLetter) {
            const lower = ch.toLowerCase();

            if ("aeiou".includes(lower)) {
                hasVowel = true;
            } else {
                hasConsonant = true;
            }
        }
    }

    return hasVowel && hasConsonant;
};

