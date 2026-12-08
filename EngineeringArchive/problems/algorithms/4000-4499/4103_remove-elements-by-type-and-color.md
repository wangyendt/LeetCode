---
id: "4103"
slug: "remove-elements-by-type-and-color"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","array"]
ac_rate: 61.70616113744076
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-elements-by-type-and-color/"
leetcode_com_url: "https://leetcode.com/problems/remove-elements-by-type-and-color/"
---

# 4103. 按类型和颜色删除元素 / Remove Elements by Type and Color

## 中文题目

给你三个整数数组 `types`、`colors` 和 `groupSize`，其中 `types` 和 `colors` 的长度为 `n`，`groupSize` 的长度为 `m`。

- `types[i]` 表示下标 `i` 处元素的类型。
- `colors[i]` 表示下标 `i` 处元素的颜色。
- `groupSize[t]` 表示类型为 `t` 的删除组需要的元素数量。

在一次操作中，如果 **恰好** `groupSize[t]` 个 **连续** 元素都具有类型 `t` 且颜色 **相同** ，你可以将它们移除。

在每次移除后，剩余的元素会重新 **相邻** ，同时保持它们的相对顺序。

如果可以通过一系列有效操作移除所有元素，返回 `true`。否则，返回 `false`。

**示例 1：**

**输入：** types = \[0,1,1,0\], colors = \[5,3,3,5\] , groupSize = \[2,2\]

**输出：** true

**解释：**

- 首先，移除下标 1 和 2 处的连续元素。这两个元素的类型均为 1，颜色均为 3，且组大小等于 `groupSize[1] = 2`。
- 剩余的序列为：`types = [0, 0]`，`colors = [5, 5]`
- 现在移除剩下的两个元素。它们的类型为 0，颜色为 5，且组大小等于 `groupSize[0] = 2`。
- 所有元素已被移除，因此答案是 `true`。

**示例 2：**

**输入：** types = \[0,1,0\], colors = \[9,9,9\], groupSize = \[3,2\]

**输出：** false

**解释：**

- 无法执行任何有效操作，因为没有一个连续组满足其所需的大小。
- 因此，无法移除所有元素，所以答案是 `false`。

**示例 3：**

**输入：** types = \[2,0,1,2\], colors = \[7,5,4,7\], groupSize = \[3,1,2\]

**输出：** false

**解释：**

- 移除下标 2 处的元素。它的类型为 1，颜色为 4，并形成一个大小为 `groupSize[1] = 1` 的连续组。
- 剩余的序列为：`types = [2, 0, 2]`，`colors = [7, 5, 7]`。
- 无法再执行进一步的操作，因此答案是 `false`。

**提示：**

- `1 <= n == types.length == colors.length <= 105`
- `1 <= m == groupSize.length <= 105`
- `0 <= types[i] <= m - 1`
- `1 <= colors[i] <= 105`
- `1 <= groupSize[t] <= n`

## English Statement

You are given three integer arrays `types`, `colors`, and `groupSize`, where `types` and `colors` have length `n`, and `groupSize` has length `m`.

- `types[i]` represents the type of the element at index `i`.
- `colors[i]` represents the color of the element at index `i`.
- `groupSize[t]` represents the required number of elements in a removable group of type `t`.

In one operation, you may remove **exactly** `groupSize[t]` **consecutive** elements if all of them have type `t` and the **same color**.

After each removal, the remaining elements become **adjacent** again while maintaining their relative order.

Return `true` if it is possible to remove all elements using a sequence of valid operations. Otherwise, return `false`.

**Example 1:**

**Input:** types = \[0,1,1,0\], colors = \[5,3,3,5\] , groupSize = \[2,2\]

**Output:** true

**Explanation:**

- First, remove the consecutive elements at indices 1 and 2. Both elements have type 1, color 3, and the group size is equal to `groupSize[1] = 2`.
- The remaining sequence is: `types = [0, 0]`, `colors = [5, 5]`
- Now remove the two remaining elements. They have type 0, color 5, and the group size is equal to `groupSize[0] = 2`.
- All elements have been removed, so the answer is `true`.

**Example 2:**

**Input:** types = \[0,1,0\], colors = \[9,9,9\], groupSize = \[3,2\]

**Output:** false

**Explanation:**

- No valid operation can be performed because no consecutive group satisfies its required size.
- Therefore, it is impossible to remove all elements, so the answer is `false`.

**Example 3:**

**Input:** types = \[2,0,1,2\], colors = \[7,5,4,7\], groupSize = \[3,1,2\]

**Output:** false

**Explanation:**​​​​​​​

- Remove the element at index 2. It has type 1, color 4, and forms a consecutive group of size `groupSize[1] = 1`.
- The remaining sequence is: `types = [2, 0, 2]`, `colors = [7, 5, 7]`.
- No further operations can be performed, so the answer is `false`.

**Constraints:**

- `1 <= n == types.length == colors.length <= 105`
- `1 <= m == groupSize.length <= 105`
- `0 <= types[i] <= m - 1`
- `1 <= colors[i] <= 105`
- `1 <= groupSize[t] <= n`

## Hints

- Treat each pair `(type, color)` as one symbol. A removable group consists of `groupSize[type]` consecutive copies of that symbol.
- Removing an available group immediately is safe. Disjoint deletions can be performed in either order, while overlapping removable groups have the same symbol and size, so either deletion leaves the same sequence.
- Maintain a stack of runs, storing each run's type, color, and count. Merge an incoming element with the top run only when both its type and color match. Remove the top run as soon as its count reaches `groupSize[type]`.
- A removal exposes earlier elements that may merge with later ones. The stack handles these changes without shifting the array. All elements can be removed exactly when the final stack is empty.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def canRemoveAll(self, types: list[int], colors: list[int], groupSize: list[int]) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool canRemoveAll(vector<int>& types, vector<int>& colors, vector<int>& groupSize) {
        
    }
};
```
