
var compressedString = function(word) {
    let comp = "";
    let i = 0;

    while (i < word.length) {
        let count = 0;
        const ch = word[i];

        while (
            i < word.length &&
            word[i] === ch &&
            count < 9
        ) {
            count++;
            i++;
        }

        comp += count + ch;
    }

    return comp;
};

