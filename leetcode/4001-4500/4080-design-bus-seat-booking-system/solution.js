var BusBooking = function(n) {
    this.seatCost = new Map();
    this.totalTime = 0;
};


BusBooking.prototype.toggle = function(seat) {
    if (this.seatCost.has(seat)) {
        this.totalTime -= this.seatCost.get(seat);
        this.seatCost.delete(seat);
    } else {
        const col = seat[0];
        const row = seat.slice(1);
        let cost = 1;

        if (col === 'A' && this.seatCost.has('B' + row)) {
            cost = 3;
        } else if (col === 'D' && this.seatCost.has('C' + row)) {
            cost = 3;
        }

        this.seatCost.set(seat, cost);
        this.totalTime += cost;
    }
};


BusBooking.prototype.getTotalTime = function() {
    return this.totalTime;
};


BusBooking.prototype.getMinTime = function() {
    return this.seatCost.size;
};
