---
id: "2769"
slug: "find-the-maximum-achievable-number"
difficulty: "Easy"
category: "Algorithms"
tags: ["math"]
ac_rate: 89.71655840772517
likes: 52
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/find-the-maximum-achievable-number/"
leetcode_com_url: "https://leetcode.com/problems/find-the-maximum-achievable-number/"
---

# 2769. 找出最大的可达成数字 / Find the Maximum Achievable Number

## 中文题目

给你两个整数 `num` 和 `t` 。如果整数 `x` 可以在执行下述操作 **不超过** `t` 次的情况下变为与 `num` 相等，则称其为 **可达成数字** ：

- 每次操作将 `x` 的值增加或减少 `1` ，同时可以选择将 `num` 的值增加或减少 `1` 。

返回所有可达成数字中的 **最大** 值 `x`。

**示例 1：**

**输入：**num = 4, t = 1

**输出：**6

**解释：**

执行下述操作可以使最大可达成数字等于 `num` ：

- 最大可达成数字减少 1 ，同时 `num` 增加 1 。

**示例 2：**

**输入：**num = 3, t = 2

**输出：**7

**解释：**

执行两次下述操作可以使最大可达成数字等于 num ：

- 最大可达成数字减少 1 ，同时 `num` 增加 1。

**提示：**

- `1 <= num, t <= 50`

## English Statement

Given two integers, `num` and `t`. A **number** `x` is **achievable** if it can become equal to `num` after applying the following operation **at most** `t` times:

- Increase or decrease `x` by `1`, and *simultaneously* increase or decrease `num` by `1`.

Return the **maximum** possible value of `x`.

**Example 1:**

**Input:** num = 4, t = 1

**Output:** 6

**Explanation:**

Apply the following operation once to make the maximum achievable number equal to `num`:

- Decrease the maximum achievable number by 1, and increase `num` by 1.

**Example 2:**

**Input:** num = 3, t = 2

**Output:** 7

**Explanation:**

Apply the following operation twice to make the maximum achievable number equal to `num`:

- Decrease the maximum achievable number by 1, and increase `num` by 1.

**Constraints:**

- `1 <= num, t <= 50`

## Hints

- Let x be the answer, it’s always optimal to decrease x in each operation and increase nums.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def theMaximumAchievableX(self, num: int, t: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int theMaximumAchievableX(int num, int t) {
        
    }
};
```
