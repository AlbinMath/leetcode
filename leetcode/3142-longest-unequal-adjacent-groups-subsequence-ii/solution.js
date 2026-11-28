
var getWordsInLongestSubsequence = function(words, groups) {
    const n = words.length;

    const dp = new Array(n).fill(1);
    const parent = new Array(n).fill(-1);

    function isValid(a, b) {
        if (a.length !== b.length) {
            return false;
        }

        let differences = 0;

        for (let i = 0; i < a.length; i++) {
            if (a[i] !== b[i]) {
                differences++;
            }
            if (differences > 1) {
                return false;
            }
        }

        return differences === 1;
    }
    let maxLength = 1;
    let lastIndex = 0;

    for (let i = 0; i < n; i++) {
        for (let j = 0; j < i; j++) {

            if (groups[i] === groups[j]) {
                continue;
            }

            if (!isValid(words[i], words[j])) {
                continue;
            }

            if (dp[j] + 1 > dp[i]) {
                dp[i] = dp[j] + 1;
                parent[i] = j;
            }
        }

        if (dp[i] > maxLength) {
            maxLength = dp[i];
            lastIndex = i;
        }
    }

    const answer = [];

    while (lastIndex !== -1) {
        answer.push(words[lastIndex]);
        lastIndex = parent[lastIndex];
    }
    answer.reverse();

    return answer;
};

