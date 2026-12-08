---
id: "2443"
slug: "sum-of-number-and-its-reverse"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","enumeration"]
ac_rate: 47.63535868592114
likes: 14
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-number-and-its-reverse/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-number-and-its-reverse/"
---

# 2443. 反转之后的数字和 / Sum of Number and Its Reverse

## 中文题目

给定一个 **非负** 整数 `num`，如果 `num` 可以表示为某个 **非负** 整数与其反转后的整数之和，则返回 `true`，否则返回 `false`。

**示例 1：**

**输入：** num = 443

**输出：** true

**解释：**

172 + 271 = 443，其中 271 是 172 反转后的整数。因此，返回 true。

**示例 2：**

**输入：** num = 63

**输出：** false

**解释：**

63 无法表示为某个非负整数与其反转后的整数之和。因此，返回 false。

**示例 3：**

**输入：** num = 181

**输出：** true

**解释：**

140 + 041 = 181，其中 041 表示 41，即 140 反转后的整数。反转后的数字可以包含前导零。因此，返回 true。

**提示：**

- `0 <= num <= 105`

## English Statement

Given a **non-negative** integer `num`, return `true` *if* `num` *can be expressed as the sum of any **non-negative** integer and its reverse, or* `false` *otherwise.*

**Example 1:**

**Input:** num = 443

**Output:** true

**Explanation:**

172 + 271 = 443, where 271 is the reverse of 172. Therefore, we return true.

**Example 2:**

**Input:** num = 63

**Output:** false

**Explanation:**

63 cannot be expressed as the sum of a non-negative integer and its reverse. Therefore, we return false.

**Example 3:**

**Input:** num = 181

**Output:** true

**Explanation:**

140 + 041 = 181, where 041 represents 41, the reverse of 140. Reversed numbers may contain leading zeros. Therefore, we return true.

**Constraints:**

- `0 <= num <= 105`

## Hints

- The constraints are small enough that we can check every number.
- To reverse a number, first convert it to a string. Then, create a new string that is the reverse of the first one. Finally, convert the new string back into a number.

## Similar Questions

- [个位数字为 K 的整数之和](https://leetcode.cn/problems/sum-of-numbers-with-units-digit-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def sumOfNumberAndReverse(self, num: int) -> bool:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool sumOfNumberAndReverse(int num) {
        
    }
};
```
