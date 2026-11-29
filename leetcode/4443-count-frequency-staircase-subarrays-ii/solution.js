var countStaircase = function(nums) {
    const n = nums.length;
    const uniqueVals = Array.from(new Set(nums)).sort((a, b) => a - b);
    const d = uniqueVals.length;
    const valToId = new Map();
    for (let i = 0; i < d; i++) {
        valToId.set(uniqueVals[i], i);
    }
    
    const arr = new Int32Array(n);
    for (let i = 0; i < n; i++) {
        arr[i] = valToId.get(nums[i]);
    }
    
    const nextOcc = new Int32Array(n);
    const lastSeen = new Int32Array(d).fill(-1);
    for (let i = n - 1; i >= 0; i--) {
        const v = arr[i];
        const nxt = lastSeen[v];
        nextOcc[i] = nxt !== -1 ? nxt : n;
        lastSeen[v] = i;
    }
    
    const maxK = Math.min(d, Math.floor((Math.sqrt(1 + 8 * n) - 1) / 2));
    
    const freq = new Int32Array(d);
    const firstPos = new Int32Array(d).fill(-1);
    
    let ans = n; // k = 1: all single-element subarrays are valid
    
    const checkOrder = (l, r) => {
        let expectedFreq = 1;
        let idx = l;
        const totalLen = r - l + 1;
        while (idx <= r) {
            const v = arr[idx];
            if (firstPos[v] === idx) {
                if (freq[v] !== expectedFreq) return false;
                expectedFreq++;
                if ((expectedFreq * (expectedFreq - 1)) / 2 === totalLen) {
                    return true;
                }
            }
            idx++;
        }
        return true;
    };
    
    for (let k = 2; k <= maxK; k++) {
        const w = (k * (k + 1)) / 2;
        const targetSq = (k * (k + 1) * (2 * k + 1)) / 6;
        const targetCube = w * w;
        
        let distinct = 0;
        let sumSq = 0;
        let sumCube = 0;
        
        for (let r = 0; r < w; r++) {
            const v = arr[r];
            const c = freq[v];
            if (c === 0) {
                distinct++;
                firstPos[v] = r;
            }
            sumSq += 2 * c + 1;
            sumCube += 3 * c * (c + 1) + 1;
            freq[v] = c + 1;
        }
        
        if (distinct === k && sumSq === targetSq && sumCube === targetCube) {
            if (checkOrder(0, w - 1)) ans++;
        }
        
        for (let r = w; r < n; r++) {
            const l = r - w;
            
            const vl = arr[l];
            let c = freq[vl];
            sumSq -= 2 * c - 1;
            sumCube -= 3 * c * (c - 1) + 1;
            c--;
            freq[vl] = c;
            if (c === 0) {
                distinct--;
                firstPos[vl] = -1;
            } else {
                firstPos[vl] = nextOcc[l];
            }
            
            // 2. Add arr[r]
            const vr = arr[r];
            c = freq[vr];
            if (c === 0) {
                distinct++;
                firstPos[vr] = r;
            }
            sumSq += 2 * c + 1;
            sumCube += 3 * c * (c + 1) + 1;
            freq[vr] = c + 1;
            
            if (distinct === k && sumSq === targetSq && sumCube === targetCube) {
                if (checkOrder(l + 1, r)) ans++;
            }
        }
        
        for (let i = n - w; i < n; i++) {
            const v = arr[i];
            freq[v] = 0;
            firstPos[v] = -1;
        }
    }
    
    return ans;
};
