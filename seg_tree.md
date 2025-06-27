---

### 🎙️ **Segment Tree Visualization Script**

---

### **Intro**

Welcome to this visualization of a Segment Tree, a powerful data structure used for range queries and updates.
In this video, we'll walk through what a segment tree is, how it works, and how we can use it for efficient sum queries.

---

### **Usage Title**

Let's begin with a quick look at where Segment Trees are used.

---

### **Array Display**

Here's an array with twelve elements. Each box shows the element's value, and the labels below indicate their indices.
We’ll use this array to demonstrate both updating individual elements and querying ranges.

---

### **Function Display**

We’ll focus on two functions: `update(index, value)` and `query(left, right)`.
Both functions run in logarithmic time — that's O(log n), making them incredibly efficient for large datasets.

---

### **Update Demonstrations**

Let’s try updating values in the array.
For example, `update(7, 3)` means we change the value at index 7 to 3.
You can see the highlighted index, and the value being replaced.
These updates simulate changes in the data — such as live edits or time-series adjustments.
Now watch as we update a few more indices.

---

### **Query Demonstrations**

Next, let’s perform some range queries.
`query(0, 11)` will calculate the sum of all elements in the array.
The highlighted range and equation build up the total step-by-step.
Each query aggregates the values in the specified interval.
These are useful for real-time analytics and prefix sum calculations.

---

### **RealTree Introduction**

The Segment Tree isn't stored as a plain array in practice.
Instead, it's often visualized as a binary tree.
Each node in this tree represents a segment, or interval, of the underlying array.

---

### **Tree Storage Explanation**

We typically store this tree in an array of size 2 \* N.
Each node’s children are at indices 2 \* node and 2 \* node + 1.
This layout lets us build and update the structure without using pointers or dynamic memory.

---

### **Node Logic**

Each node stores the sum of a specific range.
That means it equals the sum of its two children:
`tree[node] = tree[2 * node] + tree[2 * node + 1]`.

---

### **Recursion vs Iteration**

Segment Trees can be implemented both recursively and iteratively.
The recursive version makes it easier to extend the structure for more advanced operations like range updates or lazy propagation.

---

### **Implementation Notes**

When implementing the tree, it’s a good idea to allocate an array of size 4 \* N.
This ensures that even if the tree is not completely filled, there’s enough space for all nodes.
Then, updates travel from leaf nodes up to the root, updating parent nodes along the way.

---

### **Live Updates**

Now observe what happens when we update values and how the changes bubble up to the top of the tree.
The parent node always reflects the sum of its two children — maintaining consistency across the structure.

---

### **Final Note**

With that, you’ve seen how segment trees can efficiently handle both updates and range queries.
Whether for competitive programming or real-time analytics, segment trees offer a compact, elegant solution for interval-based operations.
Thanks for watching.
