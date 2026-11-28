
var checkTwoChessboards = function(coordinate1, coordinate2) {
    const color1 =
        (coordinate1.charCodeAt(0) - 96 + Number(coordinate1[1])) % 2;

    const color2 =
        (coordinate2.charCodeAt(0) - 96 + Number(coordinate2[1])) % 2;

    return color1 === color2;
};

