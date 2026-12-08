---
id: "4007"
slug: "widest-possible-fence"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","counting","enumeration"]
ac_rate: 32.680538555691555
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/widest-possible-fence/"
leetcode_com_url: "https://leetcode.com/problems/widest-possible-fence/"
---

# 4007. 栅栏的最宽宽度 / Widest Possible Fence

## 中文题目

给你一个整数数组 `planks`，其中 `planks[i]` 表示第 `i` 块木板的高度。每块木板的宽度为 1 个单位。

你想要用木板建造一个栅栏，栅栏中的所有木板必须具有 **相同** 的高度。

你可以直接使用原本的木板，或者将两块不同的原始木板组合成一块新木板，其高度 **等于** 这两块木板的高度之和。每块原始木板 **最多** 只能使用一次，并且不需要使用所有的原始木板。

返回可以建造的栅栏的 **最大可能宽度**。

**示例 1：**

**输入：** planks = \[1,3,2,5,7,5,4,2,1\]

**输出：** 4

**解释：**

我们可以得到四块高度为 5 的木板。

- `planks[3] = 5`
- `planks[5] = 5`
- `planks[0] + planks[6] = 1 + 4 = 5`
- `planks[1] + planks[2] = 3 + 2 = 5`

因此，最大宽度为 4。

**示例 2：**

**输入：** planks = \[2,3,7\]

**输出：** 1

**解释：**

- 即使组合两块不同的原始木板，也不可能形成两块高度相同的木板。
- 由于不需要使用所有的原始木板，我们可以选择任意一块木板作为栅栏。
- 因此，最大可能宽度为 1。

**提示：**

- `1 <= planks.length <= 1000`
- `1 <= planks[i] <= 109`

## English Statement

You are given an integer array `planks`, where `planks[i]` represents the height of the `ith` wooden plank. Each plank has a width of 1 unit.

You want to build a fence consisting of planks that all have the **same** height.

You may either use a plank as is, or combine **exactly** two distinct original planks into a single plank whose height **equals** the sum of their heights. Each original plank can be used **at most** once, and not all original planks need to be used.

Return the **maximum possible width** of the fence that can be built.

**Example 1:**

**Input:** planks = \[1,3,2,5,7,5,4,2,1\]

**Output:** 4

**Explanation:**

We can have four planks of height 5.

- `planks[3] = 5`
- `planks[5] = 5`
- `planks[0] + planks[6] = 1 + 4 = 5`
- `planks[1] + planks[2] = 3 + 2 = 5`

Hence, the maximum width is 4.

**Example 2:**

**Input:** planks = \[2,3,7\]

**Output:** 1

**Explanation:**

- It is impossible to form two planks of the same height, even after combining two distinct original planks.
- Since not all original planks need to be used, we can choose any one plank as the fence.
- Therefore, the maximum possible width is 1.

**Constraints:**

- `1 <= planks.length <= 1000`
- `1 <= planks[i] <= 109`

## Hints

- Fix the common fence height `h`. Every original plank of height `h` can be used by itself.
- Any remaining plank of height `x < h` can only be used by pairing it with a plank of height `h - x`.
- Using the frequency of each height, count these disjoint pairs with `min(freq[x], freq[h - x])`; when `x == h - x`, use `freq[x] / 2`.
- It is enough to try heights that occur as an original plank height or as the sum of two original plank heights. Take the maximum number of single planks and pairs over all such heights.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maximumWidth(self, planks: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumWidth(vector<int>& planks) {
        
    }
};
```
