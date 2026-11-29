
var minRotations = function(s) {
    let current = 0;
    let rotations = 0;

    for (const char of s) {
        const next = Number(char);
        const diff = Math.abs(next - current);

        rotations += Math.min(diff, 10 - diff);

        current = next;
    }

    return rotations;
};

