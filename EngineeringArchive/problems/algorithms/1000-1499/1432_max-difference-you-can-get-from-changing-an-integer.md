---
id: "1432"
slug: "max-difference-you-can-get-from-changing-an-integer"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 44.1132230274853
likes: 46
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/max-difference-you-can-get-from-changing-an-integer/"
leetcode_com_url: "https://leetcode.com/problems/max-difference-you-can-get-from-changing-an-integer/"
---

# 1432. 改变一个整数能得到的最大差值 / Max Difference You Can Get From Changing an Integer

## 中文题目

给你一个整数 `num` 。你可以对它进行以下步骤共计 **两次**：

- 选择一个数字 `x (0 <= x <= 9)`.
- 选择另一个数字 `y (0 <= y <= 9)` 。数字 `y` 可以等于 `x` 。
- 将 `num` 中所有出现 `x` 的数位都用 `y` 替换。

令两次对 `num` 的操作得到的结果分别为 `a` 和 `b` 。

请你返回 `a` 和 `b` 的 **最大差值** 。

注意，`a` 和 `b` **必须不能** 含有前导 0，并且 **不为** 0。

**示例 1：**

```
输入：num = 555
输出：888
解释：第一次选择 x = 5 且 y = 9 ，并把得到的新数字保存在 a 中。
第二次选择 x = 5 且 y = 1 ，并把得到的新数字保存在 b 中。
现在，我们有 a = 999 和 b = 111 ，最大差值为 888
```

**示例 2：**

```
输入：num = 9
输出：8
解释：第一次选择 x = 9 且 y = 9 ，并把得到的新数字保存在 a 中。
第二次选择 x = 9 且 y = 1 ，并把得到的新数字保存在 b 中。
现在，我们有 a = 9 和 b = 1 ，最大差值为 8
```

**示例 3：**

```
输入：num = 123456
输出：820000
```

**示例 4：**

```
输入：num = 10000
输出：80000
```

**示例 5：**

```
输入：num = 9288
输出：8700
```

**提示：**

- `1 <= num <= 10^8`

## English Statement

You are given an integer `num`. You will apply the following steps to `num` **two** separate times:

- Pick a digit `x (0 <= x <= 9)`.
- Pick another digit `y (0 <= y <= 9)`. Note `y` can be equal to `x`.
- Replace all the occurrences of `x` in the decimal representation of `num` by `y`.

Let `a` and `b` be the two results from applying the operation to `num` *independently*.

Return *the max difference* between `a` and `b`.

Note that neither `a` nor `b` may have any leading zeros, and **must not** be 0.

**Example 1:**

```
Input: num = 555
Output: 888
Explanation: The first time pick x = 5 and y = 9 and store the new integer in a.
The second time pick x = 5 and y = 1 and store the new integer in b.
We have now a = 999 and b = 111 and max difference = 888
```

**Example 2:**

```
Input: num = 9
Output: 8
Explanation: The first time pick x = 9 and y = 9 and store the new integer in a.
The second time pick x = 9 and y = 1 and store the new integer in b.
We have now a = 9 and b = 1 and max difference = 8
```

**Constraints:**

- `1 <= num <= 108`

## Hints

- We need to get the max and min value after changing num and the answer is max - min.
- Use brute force, try all possible changes and keep the minimum and maximum values.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def maxDiff(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maxDiff(int num) {
        
    }
};
```
