
var flowerGame = function(n, m) {
    const oddX = Math.ceil(n / 2);
    const evenX = Math.floor(n / 2);

    const oddY = Math.ceil(m / 2);
    const evenY = Math.floor(m / 2);

    return oddX * evenY + evenX * oddY;
};

