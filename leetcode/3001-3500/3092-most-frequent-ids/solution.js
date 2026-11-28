
var mostFrequentIDs = function(nums, freq) {
    const n = nums.length;

    const map = new Map();
    const heap = [];
    const ans = [];

    function push(count, id) {
        heap.push([count, id]);

        let i = heap.length - 1;

        while (i > 0) {
            const parent = Math.floor((i - 1) / 2);

            if (heap[parent][0] >= heap[i][0]) break;

            [heap[parent], heap[i]] = [heap[i], heap[parent]];

            i = parent;
        }
    }

    function pop() {
        const top = heap[0];
        const last = heap.pop();

        if (heap.length > 0) {
            heap[0] = last;

            let i = 0;

            while (true) {
                let largest = i;
                const left = 2 * i + 1;
                const right = 2 * i + 2;

                if (
                    left < heap.length &&
                    heap[left][0] > heap[largest][0]
                ) {
                    largest = left;
                }

                if (
                    right < heap.length &&
                    heap[right][0] > heap[largest][0]
                ) {
                    largest = right;
                }

                if (largest === i) break;

                [heap[i], heap[largest]] =
                    [heap[largest], heap[i]];

                i = largest;
            }
        }

        return top;
    }

    for (let i = 0; i < n; i++) {
        const id = nums[i];
        const change = freq[i];

        const newCount = (map.get(id) || 0) + change;

        if (newCount === 0) {
            map.delete(id);
        } else {
            map.set(id, newCount);

            push(newCount, id);
        }

        while (heap.length > 0) {
            const [count, topId] = heap[0];

            if (map.get(topId) === count) {
                break;
            }

            pop();
        }

        ans.push(heap.length > 0 ? heap[0][0] : 0);
    }

    return ans;
};

