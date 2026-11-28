
var getEncryptedString = function(s, k) {
    let result = "";
    const n = s.length;

    for (let i = 0; i < n; i++) {
        const newIndex = (i + k) % n;
        result += s[newIndex];
    }

    return result;
};

