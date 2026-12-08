---
id: "4070"
slug: "minimum-rotations-to-dial-a-number-i"
difficulty: "Easy"
category: "Algorithms"
tags: []
ac_rate: 79.18781725888324
likes: 2
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-rotations-to-dial-a-number-i/"
leetcode_com_url: "https://leetcode.com/problems/minimum-rotations-to-dial-a-number-i/"
---

# 4070. 拨号的最少旋转次数 I / Minimum Rotations to Dial a Number I

## 中文题目

给你一个长度为 10、由数字组成的字符串 `s`。

拨号盘上的数字 0 到 9 按顺序排列，且拨号盘是**环形**的，因此 0 和 9 相邻。指针最初指向 0。

要**按顺序**拨出 `s` 中的每个数字，需要旋转指针，直到它指向该数字。每次旋转都会将指针移动到一个**相邻**的数字，你可以向**任一**方向旋转。如果指针已经指向要拨出的数字，则无需旋转。

返回拨出 `s` 中所有数字所需的**最少**总旋转次数。

**示例 1：**

**输入：** s = "0192837465"

**输出：** 25

**解释：**

| 步骤 | 起始数字 | 目标数字 | 旋转次数 |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 1 |
| 3 | 1 | 9 | 2 |
| 4 | 9 | 2 | 3 |
| 5 | 2 | 8 | 4 |
| 6 | 8 | 3 | 5 |
| 7 | 3 | 7 | 4 |
| 8 | 7 | 4 | 3 |
| 9 | 4 | 6 | 2 |
| 10 | 6 | 5 | 1 |

总旋转次数为 `0 + 1 + 2 + 3 + 4 + 5 + 4 + 3 + 2 + 1 = 25`，这是最少的总旋转次数。

**示例 2：**

**输入：** s = "1200210200"

**输出：** 12

**解释：**

| 步骤 | 起始数字 | 目标数字 | 旋转次数 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 2 | 1 | 2 | 1 |
| 3 | 2 | 0 | 2 |
| 4 | 0 | 0 | 0 |
| 5 | 0 | 2 | 2 |
| 6 | 2 | 1 | 1 |
| 7 | 1 | 0 | 1 |
| 8 | 0 | 2 | 2 |
| 9 | 2 | 0 | 2 |
| 10 | 0 | 0 | 0 |

总旋转次数为 `1 + 1 + 2 + 0 + 2 + 1 + 1 + 2 + 2 + 0 = 12`，这是最少的总旋转次数。

**提示：**

- `s.length == 10`
- `s` 仅由数字 `'0'` 到 `'9'` 组成

## English Statement

You are given a string `s` of length 10 consisting of digits.

The dial contains the digits 0 through 9 in order and is **circular**, so 0 and 9 are adjacent. The pointer initially points to 0.

To dial each digit of `s` **in order**, rotate the pointer until it points to that digit. Each rotation moves the pointer to an **adjacent** digit, and you may rotate in **either** direction. Dialing a digit that the pointer already points to requires no rotations.

Return the **minimum** total number of rotations needed to dial every digit of `s`.

**Example 1:**

**Input:** s = "0192837465"

**Output:** 25

**Explanation:**

| Step | From | To | Rotations |
| --- | --- | --- | --- |
| 1 | 0 | 0 | 0 |
| 2 | 0 | 1 | 1 |
| 3 | 1 | 9 | 2 |
| 4 | 9 | 2 | 3 |
| 5 | 2 | 8 | 4 |
| 6 | 8 | 3 | 5 |
| 7 | 3 | 7 | 4 |
| 8 | 7 | 4 | 3 |
| 9 | 4 | 6 | 2 |
| 10 | 6 | 5 | 1 |

The total is `0 + 1 + 2 + 3 + 4 + 5 + 4 + 3 + 2 + 1 = 25`, which is the minimum total number of rotations.

**Example 2:**

**Input:** s = "1200210200"

**Output:** 12

**Explanation:**

| Step | From | To | Rotations |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 2 | 1 | 2 | 1 |
| 3 | 2 | 0 | 2 |
| 4 | 0 | 0 | 0 |
| 5 | 0 | 2 | 2 |
| 6 | 2 | 1 | 1 |
| 7 | 1 | 0 | 1 |
| 8 | 0 | 2 | 2 |
| 9 | 2 | 0 | 2 |
| 10 | 0 | 0 | 0 |

The total is `1 + 1 + 2 + 0 + 2 + 1 + 1 + 2 + 2 + 0 = 12`, which is the minimum total number of rotations.

**Constraints:**

- `s.length == 10`
- `s` consists only of digits `'0'` to `'9'`

## Hints

- For each digit, let `d` be its absolute difference from the pointer's current digit. The minimum rotations needed are `min(d, 10 - d)`.

## Similar Questions

- [拨号的最少旋转次数 II](https://leetcode.cn/problems/minimum-rotations-to-dial-a-number-ii/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minRotations(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minRotations(string s) {
        
    }
};
```
