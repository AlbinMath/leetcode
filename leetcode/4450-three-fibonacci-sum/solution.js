var threeFibonacciSum = function(n) {
    let a = 0, b = 1, c = 1;
    while (a + b + c < n) {
        let next = b + c;
        a = b;
        b = c;
        c = next;
    }
    return a + b + c === n;
};
