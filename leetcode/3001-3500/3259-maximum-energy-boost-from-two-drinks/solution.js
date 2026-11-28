
var maxEnergyBoost = function(energyDrinkA, energyDrinkB) {
    const n = energyDrinkA.length;

    const dpA = new Array(n).fill(0);
    const dpB = new Array(n).fill(0);

    dpA[0] = energyDrinkA[0];
    dpB[0] = energyDrinkB[0];

    for (let i = 1; i < n; i++) {
        if (i === 1) {
            dpA[i] = dpA[i - 1] + energyDrinkA[i];
            dpB[i] = dpB[i - 1] + energyDrinkB[i];
        } else {
            dpA[i] = Math.max(
                dpA[i - 1],
                dpB[i - 2]
            ) + energyDrinkA[i];

            dpB[i] = Math.max(
                dpB[i - 1],
                dpA[i - 2]
            ) + energyDrinkB[i];
        }
    }

    return Math.max(dpA[n - 1], dpB[n - 1]);
};

