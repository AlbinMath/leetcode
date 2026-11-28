var accountBalanceAfterPurchase = function(purchaseAmount) {
    let roundedAmount = Math.round(purchaseAmount / 10) * 10;

    return 100 - roundedAmount;
};
