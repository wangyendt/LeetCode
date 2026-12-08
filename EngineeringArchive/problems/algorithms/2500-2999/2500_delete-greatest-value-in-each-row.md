---
id: "2500"
slug: "delete-greatest-value-in-each-row"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","matrix","sorting","simulation","heap-priority-queue"]
ac_rate: 82.53194854041116
likes: 68
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/delete-greatest-value-in-each-row/"
leetcode_com_url: "https://leetcode.com/problems/delete-greatest-value-in-each-row/"
---

# 2500. 删除每行中的最大值 / Delete Greatest Value in Each Row

## 中文题目

给你一个 `m x n` 大小的矩阵 `grid` ，由若干正整数组成。

执行下述操作，直到 `grid` 变为空矩阵：

- 从每一行删除值最大的元素。如果存在多个这样的值，删除其中任何一个。
- 将删除元素中的最大值与答案相加。

**注意** 每执行一次操作，矩阵中列的数据就会减 1 。

返回执行上述操作后的答案。

**示例 1：**

![](https://assets.leetcode.com/uploads/2022/10/19/q1ex1.jpg)

```
输入：grid = [[1,2,4],[3,3,1]]
输出：8
解释：上图展示在每一步中需要移除的值。
- 在第一步操作中，从第一行删除 4 ，从第二行删除 3（注意，有两个单元格中的值为 3 ，我们可以删除任一）。在答案上加 4 。
- 在第二步操作中，从第一行删除 2 ，从第二行删除 3 。在答案上加 3 。
- 在第三步操作中，从第一行删除 1 ，从第二行删除 1 。在答案上加 1 。
最终，答案 = 4 + 3 + 1 = 8 。
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2022/10/19/q1ex2.jpg)

```
输入：grid = [[10]]
输出：10
解释：上图展示在每一步中需要移除的值。
- 在第一步操作中，从第一行删除 10 。在答案上加 10 。
最终，答案 = 10 。
```

**提示：**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 50`
- `1 <= grid[i][j] <= 100`

## English Statement

You are given an `m x n` matrix `grid` consisting of positive integers.

Perform the following operation until `grid` becomes empty:

- Delete the element with the greatest value from each row. If multiple such elements exist, delete any of them.
- Add the maximum of deleted elements to the answer.

**Note** that the number of columns decreases by one after each operation.

Return *the answer after performing the operations described above*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2022/10/19/q1ex1.jpg)

```
Input: grid = [[1,2,4],[3,3,1]]
Output: 8
Explanation: The diagram above shows the removed values in each step.
- In the first operation, we remove 4 from the first row and 3 from the second row (notice that, there are two cells with value 3 and we can remove any of them). We add 4 to the answer.
- In the second operation, we remove 2 from the first row and 3 from the second row. We add 3 to the answer.
- In the third operation, we remove 1 from the first row and 1 from the second row. We add 1 to the answer.
The final answer = 4 + 3 + 1 = 8.
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2022/10/19/q1ex2.jpg)

```
Input: grid = [[10]]
Output: 10
Explanation: The diagram above shows the removed values in each step.
- In the first operation, we remove 10 from the first row. We add 10 to the answer.
The final answer = 10.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 50`
- `1 <= grid[i][j] <= 100`

## Hints

- Iterate from the first to the last row and if there exist some unmarked cells, take a maximum from them and mark that cell as visited.
- Add a maximum of newly marked cells to answer and repeat that operation until the whole matrix becomes marked.

## Similar Questions

- [相等行列对](https://leetcode.cn/problems/equal-row-and-column-pairs/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def deleteGreatestValue(self, grid: list[list[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int deleteGreatestValue(vector<vector<int>>& grid) {
        
    }
};
```
