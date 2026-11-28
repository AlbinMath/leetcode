
var resultsArray = function(queries, k) {
    const heap = [];
    const result = [];

    // Insert into Max Heap
    function push(value) {
        heap.push(value);

        let i = heap.length - 1;

        while (i > 0) {
            const parent = Math.floor((i - 1) / 2);

            if (heap[parent] >= heap[i]) break;

            [heap[parent], heap[i]] = [heap[i], heap[parent]];

            i = parent;
        }
    }

    // Remove the maximum element
    function pop() {
        const max = heap[0];
        const last = heap.pop();

        if (heap.length > 0) {
            heap[0] = last;

            let i = 0;

            while (true) {
                let largest = i;
                const left = 2 * i + 1;
                const right = 2 * i + 2;

                if (left < heap.length &&
                    heap[left] > heap[largest]) {
                    largest = left;
                }

                if (right < heap.length &&
                    heap[right] > heap[largest]) {
                    largest = right;
                }

                if (largest === i) break;

                [heap[i], heap[largest]] =
                    [heap[largest], heap[i]];

                i = largest;
            }
        }

        return max;
    }

    for (const [x, y] of queries) {
        const distance = Math.abs(x) + Math.abs(y);

        if (heap.length < k) {
            push(distance);
        } else if (distance < heap[0]) {
            pop();
            push(distance);
        }

        if (heap.length < k) {
            result.push(-1);
        } else {
            result.push(heap[0]);
        }
    }

    return result;
};

