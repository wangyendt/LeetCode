---
id: "3861"
slug: "minimum-capacity-box"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 70.88391177979142
likes: 3
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-capacity-box/"
leetcode_com_url: "https://leetcode.com/problems/minimum-capacity-box/"
---

# 3861. 容量最小的箱子 / Minimum Capacity Box

## 中文题目

给你一个整数数组 `capacity`，其中 `capacity[i]` 表示第 `i` 个箱子的容量，以及一个整数 `itemSize`，表示一个物品的大小。

如果第 `i` 个箱子的容量满足 `capacity[i] >= itemSize`，那么该箱子可以存放该物品。

要求返回可以存放该物品的容量 **最小** 的箱子的下标。如果有多个这样的箱子，返回下标 **最小** 的一个。

如果没有任何箱子可以存放该物品，则返回 -1。

**示例 1：**

**输入：** capacity = \[1,5,3,7\], itemSize = 3

**输出：** 2

**解释：**

下标为 2 的箱子容量为 3，是可以存放该物品的容量最小的箱子，因此答案是 2。

**示例 2：**

**输入：** capacity = \[3,5,4,3\], itemSize = 2

**输出：** 0

**解释：**

可以存放该物品的最小容量为 3，出现在下标 0 和 3。由于下标 0 更小，因此答案是 0。

**示例 3：**

**输入：** capacity = \[4\], itemSize = 5

**输出：** -1

**解释：**

没有任何箱子的容量足够存放该物品，因此答案是 -1。

**提示：**

- `1 <= capacity.length <= 100`
- `1 <= capacity[i] <= 100`
- `1 <= itemSize <= 100`

## English Statement

You are given an integer array `capacity`, where `capacity[i]` represents the capacity of the `ith` box, and an integer `itemSize` representing the size of an item.

The `ith` box can store the item if `capacity[i] >= itemSize`.

Return an integer denoting the index of the box with the **minimum** capacity that can store the item. If multiple such boxes exist, return the **smallest index**.

If no box can store the item, return -1.

**Example 1:**

**Input:** capacity = \[1,5,3,7\], itemSize = 3

**Output:** 2

**Explanation:**

The box at index 2 has a capacity of 3, which is the minimum capacity that can store the item. Thus, the answer is 2.

**Example 2:**

**Input:** capacity = \[3,5,4,3\], itemSize = 2

**Output:** 0

**Explanation:**

The minimum capacity that can store the item is 3, and it appears at indices 0 and 3. Thus, the answer is 0.

**Example 3:**

**Input:** capacity = \[4\], itemSize = 5

**Output:** -1

**Explanation:**

No box has enough capacity to store the item, so the answer is -1.

**Constraints:**

- `1 <= capacity.length <= 100`
- `1 <= capacity[i] <= 100`
- `1 <= itemSize <= 100`

## Hints

- Iterate to find the minimum capacity >= `itemSize`, updating index only on strictly smaller finds.
- Handle ties by keeping the earliest index.
- Return `-1` if no valid box exists.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minimumIndex(self, capacity: list[int], itemSize: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minimumIndex(vector<int>& capacity, int itemSize) {
        
    }
};
```
