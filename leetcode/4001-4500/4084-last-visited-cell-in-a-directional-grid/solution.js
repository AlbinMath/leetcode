var lastVisitedCell = function(grid) {
    const m = grid.length;
    const n = grid[0].length;
    const visited = new Uint8Array(m * n);

    let r = 0, c = 0;

    while (true) {
        visited[r * n + c] = 1;
        const dir = grid[r][c];
        let nr = r, nc = c;

        if (dir === 'L') nc--;
        else if (dir === 'R') nc++;
        else if (dir === 'U') nr--;
        else if (dir === 'D') nr++;

        if (nr < 0 || nr >= m || nc < 0 || nc >= n || visited[nr * n + nc]) {
            return [r, c];
        }

        r = nr;
        c = nc;
    }
};
