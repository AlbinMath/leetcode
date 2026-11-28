
var areaOfMaxDiagonal = function(dimensions) {
    let maxDiagonal = 0;
    let maxArea = 0;

    for (const [length, width] of dimensions) {
        const diagonal = length * length + width * width;
        const area = length * width;

        if (
            diagonal > maxDiagonal ||
            (diagonal === maxDiagonal && area > maxArea)
        ) {
            maxDiagonal = diagonal;
            maxArea = area;
        }
    }

    return maxArea;
};

