
var convertDateToBinary = function(date) {
    const parts = date.split("-");

    const year = Number(parts[0]).toString(2);
    const month = Number(parts[1]).toString(2);
    const day = Number(parts[2]).toString(2);

    return year + "-" + month + "-" + day;
};

