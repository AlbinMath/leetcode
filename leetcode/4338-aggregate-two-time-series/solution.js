var aggregateTimeSeries = function(series1, series2) {
    let i = 0;
    let j = 0;

    const n = series1.length;
    const m = series2.length;

    const result = [];

    while (i < n || j < m) {
        let timestamp;

        if (j >= m || (i < n && series1[i][0] < series2[j][0])) {
            timestamp = series1[i][0];
        } else if (i >= n || series2[j][0] < series1[i][0]) {
            timestamp = series2[j][0];
        } else {
            timestamp = series1[i][0];
        }

        const value1 = i < n ? series1[i][1] : 0;
        const value2 = j < m ? series2[j][1] : 0;

        result.push([timestamp, value1 + value2]);

        if (i < n && series1[i][0] === timestamp) {
            i++;
        }

        if (j < m && series2[j][0] === timestamp) {
            j++;
        }
    }

    return result;
};
