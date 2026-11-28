
var isReachableAtTime = function(sx, sy, fx, fy, t) {
    let dx = Math.abs(fx - sx);
    let dy = Math.abs(fy - sy);

    let minTime = Math.max(dx, dy);

    if (dx === 0 && dy === 0 && t === 1) {
        return false;
    }

    return minTime <= t;
};

