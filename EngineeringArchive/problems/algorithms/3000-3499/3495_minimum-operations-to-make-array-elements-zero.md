---
id: "3495"
slug: "minimum-operations-to-make-array-elements-zero"
difficulty: "Hard"
category: "Algorithms"
tags: ["bit-manipulation","array","math"]
ac_rate: 52.91918033604228
likes: 29
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-operations-to-make-array-elements-zero/"
leetcode_com_url: "https://leetcode.com/problems/minimum-operations-to-make-array-elements-zero/"
---

# 3495. 使数组元素都变为零的最少操作次数 / Minimum Operations to Make Array Elements Zero

## 中文题目

给你一个二维数组 `queries`，其中 `queries[i]` 形式为 `[l, r]`。每个 `queries[i]` 表示了一个元素范围从 `l` 到 `r` （包括 **l** 和 **r** ）的整数数组 `nums` 。

在一次操作中，你可以：

- 选择一个查询数组中的两个整数 `a` 和 `b`。
- 将它们替换为 `floor(a / 4)` 和 `floor(b / 4)`。

你的任务是确定对于每个查询，将数组中的所有元素都变为零的 **最少** 操作次数。返回所有查询结果的总和。

**示例 1：**

**输入：** queries = \[\[1,2\],\[2,4\]\]

**输出：** 3

**解释：**

对于 `queries[0]`：

- 初始数组为 `nums = [1, 2]`。
- 在第一次操作中，选择 `nums[0]` 和 `nums[1]`。数组变为 `[0, 0]`。
- 所需的最小操作次数为 1。

对于 `queries[1]`：

- 初始数组为 `nums = [2, 3, 4]`。
- 在第一次操作中，选择 `nums[0]` 和 `nums[2]`。数组变为 `[0, 3, 1]`。
- 在第二次操作中，选择 `nums[1]` 和 `nums[2]`。数组变为 `[0, 0, 0]`。
- 所需的最小操作次数为 2。

输出为 `1 + 2 = 3`。

**示例 2：**

**输入：** queries = \[\[2,6\]\]

**输出：** 4

**解释：**

对于 `queries[0]`：

- 初始数组为 `nums = [2, 3, 4, 5, 6]`。
- 在第一次操作中，选择 `nums[0]` 和 `nums[3]`。数组变为 `[0, 3, 4, 1, 6]`。
- 在第二次操作中，选择 `nums[2]` 和 `nums[4]`。数组变为 `[0, 3, 1, 1, 1]`。
- 在第三次操作中，选择 `nums[1]` 和 `nums[2]`。数组变为 `[0, 0, 0, 1, 1]`。
- 在第四次操作中，选择 `nums[3]` 和 `nums[4]`。数组变为 `[0, 0, 0, 0, 0]`。
- 所需的最小操作次数为 4。

输出为 4。

**提示：**

- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `queries[i] == [l, r]`
- `1 <= l < r <= 109`

## English Statement

You are given a 2D array `queries`, where `queries[i]` is of the form `[l, r]`. Each `queries[i]` defines an array of integers `nums` consisting of elements ranging from `l` to `r`, both **inclusive**.

In one operation, you can:

- Select two integers `a` and `b` from the array.
- Replace them with `floor(a / 4)` and `floor(b / 4)`.

Your task is to determine the **minimum** number of operations required to reduce all elements of the array to zero for each query. Return the sum of the results for all queries.

**Example 1:**

**Input:** queries = \[\[1,2\],\[2,4\]\]

**Output:** 3

**Explanation:**

For `queries[0]`:

- The initial array is `nums = [1, 2]`.
- In the first operation, select `nums[0]` and `nums[1]`. The array becomes `[0, 0]`.
- The minimum number of operations required is 1.

For `queries[1]`:

- The initial array is `nums = [2, 3, 4]`.
- In the first operation, select `nums[0]` and `nums[2]`. The array becomes `[0, 3, 1]`.
- In the second operation, select `nums[1]` and `nums[2]`. The array becomes `[0, 0, 0]`.
- The minimum number of operations required is 2.

The output is `1 + 2 = 3`.

**Example 2:**

**Input:** queries = \[\[2,6\]\]

**Output:** 4

**Explanation:**

For `queries[0]`:

- The initial array is `nums = [2, 3, 4, 5, 6]`.
- In the first operation, select `nums[0]` and `nums[3]`. The array becomes `[0, 3, 4, 1, 6]`.
- In the second operation, select `nums[2]` and `nums[4]`. The array becomes `[0, 3, 1, 1, 1]`.
- In the third operation, select `nums[1]` and `nums[2]`. The array becomes `[0, 0, 0, 1, 1]`.
- In the fourth operation, select `nums[3]` and `nums[4]`. The array becomes `[0, 0, 0, 0, 0]`.
- The minimum number of operations required is 4.

The output is 4.

**Constraints:**

- `1 <= queries.length <= 105`
- `queries[i].length == 2`
- `queries[i] == [l, r]`
- `1 <= l < r <= 109`

## Hints

- For a number `x`, the number of `"/4"` operations to change it to 0 is `floor(log4(x)) + 1`.
- Always pair the 2 numbers with the maximum `"/4"` operations needed.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minOperations(self, queries: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long minOperations(vector<vector<int>>& queries) {
        
    }
};
```
