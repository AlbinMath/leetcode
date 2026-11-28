var canMakeSubsequence = function(str1, str2) {
    let i = 0;
    let j = 0;

    while (i < str1.length && j < str2.length) {
        let next = String.fromCharCode(
            (str1.charCodeAt(i) - 97 + 1) % 26 + 97
        );

        if (str1[i] === str2[j] || next === str2[j]) {
            j++;
        }

        i++;
    }

    return j === str2.length;
};
