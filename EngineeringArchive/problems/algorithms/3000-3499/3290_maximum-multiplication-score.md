---
id: "3290"
slug: "maximum-multiplication-score"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 45.5639908359912
likes: 35
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/maximum-multiplication-score/"
leetcode_com_url: "https://leetcode.com/problems/maximum-multiplication-score/"
---

# 3290. 最高乘法得分 / Maximum Multiplication Score

## 中文题目

给你一个大小为 4 的整数数组 `a` 和一个大小 **至少**为 4 的整数数组 `b`。

你需要从数组 `b` 中选择四个下标 `i0`, `i1`, `i2`, 和 `i3`，并满足 `i0 < i1 < i2 < i3`。你的得分将是 `a[0] * b[i0] + a[1] * b[i1] + a[2] * b[i2] + a[3] * b[i3]` 的值。

返回你能够获得的 **最大** 得分。

**示例 1：**

**输入：** a = \[3,2,5,6\], b = \[2,-6,4,-5,-3,2,-7\]

**输出：** 26

**解释：**  
 选择下标 0, 1, 2 和 5。得分为 `3 * 2 + 2 * (-6) + 5 * 4 + 6 * 2 = 26`。

**示例 2：**

**输入：** a = \[-1,4,5,-2\], b = \[-5,-1,-3,-2,-4\]

**输出：** -1

**解释：**  
 选择下标 0, 1, 3 和 4。得分为 `(-1) * (-5) + 4 * (-1) + 5 * (-2) + (-2) * (-4) = -1`。

**提示：**

- `a.length == 4`
- `4 <= b.length <= 105`
- `-105 <= a[i], b[i] <= 105`

## English Statement

You are given an integer array `a` of size 4 and another integer array `b` of size **at least** 4.

You need to choose 4 indices `i0`, `i1`, `i2`, and `i3` from the array `b` such that `i0 < i1 < i2 < i3`. Your score will be equal to the value `a[0] * b[i0] + a[1] * b[i1] + a[2] * b[i2] + a[3] * b[i3]`.

Return the **maximum** score you can achieve.

**Example 1:**

**Input:** a = \[3,2,5,6\], b = \[2,-6,4,-5,-3,2,-7\]

**Output:** 26

**Explanation:**  
 We can choose the indices 0, 1, 2, and 5. The score will be `3 * 2 + 2 * (-6) + 5 * 4 + 6 * 2 = 26`.

**Example 2:**

**Input:** a = \[-1,4,5,-2\], b = \[-5,-1,-3,-2,-4\]

**Output:** -1

**Explanation:**  
 We can choose the indices 0, 1, 3, and 4. The score will be `(-1) * (-5) + 4 * (-1) + 5 * (-2) + (-2) * (-4) = -1`.

**Constraints:**

- `a.length == 4`
- `4 <= b.length <= 105`
- `-105 <= a[i], b[i] <= 105`

## Hints

- Try using dynamic programming.
- Consider a dp with the following states: The current position in the array b, and the number of indices considered.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxScore(self, a: List[int], b: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long maxScore(vector<int>& a, vector<int>& b) {
        
    }
};
```
