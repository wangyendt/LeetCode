---
id: "3468"
slug: "find-the-number-of-copy-arrays"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","math"]
ac_rate: 50.46401680966556
likes: 10
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-number-of-copy-arrays/"
leetcode_com_url: "https://leetcode.com/problems/find-the-number-of-copy-arrays/"
---

# 3468. 可行数组的数目 / Find the Number of Copy Arrays

## 中文题目

给你一个长度为 `n` 的数组 `original` 和一个长度为 `n x 2` 的二维数组 `bounds`，其中 `bounds[i] = [ui, vi]`。

你需要找到长度为 `n` 且满足以下条件的 **可能的** 数组 `copy` 的数量：

1. 对于 `1 <= i <= n - 1` ，都有 `(copy[i] - copy[i - 1]) == (original[i] - original[i - 1])` 。
2. 对于 `0 <= i <= n - 1` ，都有 `ui <= copy[i] <= vi`<sub> </sub>。

返回满足这些条件的数组数目。

**示例 1**

**输入：**original = \[1,2,3,4\], bounds = \[\[1,2\],\[2,3\],\[3,4\],\[4,5\]\]

**输出：**2

**解释：**

可能的数组为：

- `[1, 2, 3, 4]`
- `[2, 3, 4, 5]`

**示例 2**

**输入：**original = \[1,2,3,4\], bounds = \[\[1,10\],\[2,9\],\[3,8\],\[4,7\]\]

**输出：**4

**解释：**

可能的数组为：

- `[1, 2, 3, 4]`
- `[2, 3, 4, 5]`
- `[3, 4, 5, 6]`
- `[4, 5, 6, 7]`

**示例 3**

**输入：**original = \[1,2,1,2\], bounds = \[\[1,1\],\[2,3\],\[3,3\],\[2,3\]\]

**输出：**0

**解释：**

没有可行的数组。

**提示：**

- `2 <= n == original.length <= 105`
- `1 <= original[i] <= 109`
- `bounds.length == n`
- `bounds[i].length == 2`
- `1 <= bounds[i][0] <= bounds[i][1] <= 109`

## English Statement

You are given an array `original` of length `n` and a 2D array `bounds` of length `n x 2`, where `bounds[i] = [ui, vi]`.

You need to find the number of **possible** arrays `copy` of length `n` such that:

1. `(copy[i] - copy[i - 1]) == (original[i] - original[i - 1])` for `1 <= i <= n - 1`.
2. `ui <= copy[i] <= vi` for `0 <= i <= n - 1`.

Return the number of such arrays.

**Example 1:**

**Input:** original = \[1,2,3,4\], bounds = \[\[1,2\],\[2,3\],\[3,4\],\[4,5\]\]

**Output:** 2

**Explanation:**

The possible arrays are:

- `[1, 2, 3, 4]`
- `[2, 3, 4, 5]`

**Example 2:**

**Input:** original = \[1,2,3,4\], bounds = \[\[1,10\],\[2,9\],\[3,8\],\[4,7\]\]

**Output:** 4

**Explanation:**

The possible arrays are:

- `[1, 2, 3, 4]`
- `[2, 3, 4, 5]`
- `[3, 4, 5, 6]`
- `[4, 5, 6, 7]`

**Example 3:**

**Input:** original = \[1,2,1,2\], bounds = \[\[1,1\],\[2,3\],\[3,3\],\[2,3\]\]

**Output:** 0

**Explanation:**

No array is possible.

**Constraints:**

- `2 <= n == original.length <= 105`
- `1 <= original[i] <= 109`
- `bounds.length == n`
- `bounds[i].length == 2`
- `1 <= bounds[i][0] <= bounds[i][1] <= 109`

## Hints

- `copy[0]` uniquely determines all other values.
- Possible values for `copy[0]` are in `[u[0], v[0]]`.
- From left to right, compute valid ranges for each index by intersecting bounds with the previous range.
- The answer is the size of the valid range for the last index.

## Similar Questions

- [区间和的个数](https://leetcode.cn/problems/count-of-range-sum/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countArrays(self, original: List[int], bounds: List[List[int]]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countArrays(vector<int>& original, vector<vector<int>>& bounds) {
        
    }
};
```
