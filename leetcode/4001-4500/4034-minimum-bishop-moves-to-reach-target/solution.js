var minBishopMoves = function(source, target) {
    const [sr, sc] = source;
    const [tr, tc] = target;

    const rowDiff = Math.abs(sr - tr);
    const colDiff = Math.abs(sc - tc);

    if (rowDiff === colDiff) {
        return 1;
    }

    if ((sr + sc) % 2 !== (tr + tc) % 2) {
        return -1;
    }

    return 2;
};
