
var maxAlternatingSum = function(nums) {
    const NEG = -Infinity;

    let noEven = NEG;
    let noOdd = NEG;
    let delEven = NEG;
    let delOdd = NEG;

    let answer = NEG;

    for (const x of nums) {
        const oldNoEven = noEven;
        const oldNoOdd = noOdd;
        const oldDelEven = delEven;
        const oldDelOdd = delOdd;

        noOdd = Math.max(x, oldNoEven + x);
        noEven = oldNoOdd - x;

        delEven = Math.max(
            oldNoEven,
            oldDelOdd - x
        );

        delOdd = Math.max(
            oldNoOdd,
            oldDelEven + x
        );

        answer = Math.max(
            answer,
            noEven,
            noOdd,
            delEven,
            delOdd
        );
    }

    return answer;
};

