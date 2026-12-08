---
id: "4071"
slug: "minimum-rotations-to-dial-a-number-ii"
difficulty: "Medium"
category: "Algorithms"
tags: []
ac_rate: 66.82027649769586
likes: 1
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/minimum-rotations-to-dial-a-number-ii/"
leetcode_com_url: "https://leetcode.com/problems/minimum-rotations-to-dial-a-number-ii/"
---

# 4071. 拨号的最少旋转次数 II / Minimum Rotations to Dial a Number II

## 中文题目

给你一个整数 `n` 和一个长度为 `n`、由数字组成的字符串 `s`。

拨号盘上的数字 0 到 9 按顺序排列，且拨号盘是**环形**的，因此 0 和 9 相邻。指针最初指向 0。

要**按顺序**拨出 `s` 中的每个数字，需要旋转指针，直到它指向该数字。每次旋转都会将指针移动到一个**相邻**的数字，你可以向**任一**方向旋转。如果指针已经指向要拨出的数字，则无需旋转。

在拨号之前，你可以执行以下操作**至多一次**：

- 选择一个满足 `0 <= k < n` 的下标 `k`，并**反转****后缀** `s[k..n - 1]`。

通过最优地选择是否执行该操作以及反转哪个后缀，返回拨出操作后的字符串所需的**最少**总旋转次数。

字符串的**后缀**是从字符串中的任意位置开始、延伸到字符串末尾的连续字符序列。

**示例 1：**

**输入：** n = 4, s = "1502"

**输出：** 9

**解释：**

反转从 `k = 1` 开始的后缀，得到 `"1205"`，然后拨出该字符串。

| 步骤 | 起始数字 | 目标数字 | 旋转次数 |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 2 | 1 | 2 | 1 |
| 3 | 2 | 0 | 2 |
| 4 | 0 | 5 | 5 |

总旋转次数为 `1 + 1 + 2 + 5 = 9`，这是最少的总旋转次数。

**示例 2：**

**输入：** n = 4, s = "2916"

**输出：** 12

**解释：**

选择不反转任何后缀，直接拨出 `"2916"`。

| 步骤 | 起始数字 | 目标数字 | 旋转次数 |
| --- | --- | --- | --- |
| 1 | 0 | 2 | 2 |
| 2 | 2 | 9 | 3 |
| 3 | 9 | 1 | 2 |
| 4 | 1 | 6 | 5 |

总旋转次数为 `2 + 3 + 2 + 5 = 12`，这是最少的总旋转次数。

**示例 3：**

**输入：** n = 4, s = "4219"

**输出：** 6

**解释：**

反转从 `k = 0` 开始的后缀，即反转整个字符串，得到 `"9124"`，然后拨出该字符串。

| 步骤 | 起始数字 | 目标数字 | 旋转次数 |
| --- | --- | --- | --- |
| 1 | 0 | 9 | 1 |
| 2 | 9 | 1 | 2 |
| 3 | 1 | 2 | 1 |
| 4 | 2 | 4 | 2 |

总旋转次数为 `1 + 2 + 1 + 2 = 6`，这是最少的总旋转次数。

**提示：**

- `1 <= n == s.length <= 105`​​​​​​​
- `s` 仅由数字 `'0'` 到 `'9'` 组成

## English Statement

You are given an integer `n` and a string `s` of length `n` consisting of digits.

The dial contains the digits 0 through 9 in order and is **circular**, so 0 and 9 are adjacent. The pointer initially points to 0.

To dial each digit of `s` **in order**, rotate the pointer until it points to that digit. Each rotation moves the pointer to an **adjacent** digit, and you may rotate in **either** direction. Dialing a digit that the pointer already points to requires no rotations.

Before dialing, you may perform the following operation **at most once**:

- Choose an index `k` such that `0 <= k < n` and **reverse** the **suffix** `s[k..n - 1]`.

Return the **minimum** total number of rotations needed to dial the string after optimally choosing whether to perform the operation and which suffix to reverse.

**Example 1:**

**Input:** n = 4, s = "1502"

**Output:** 9

**Explanation:**

Reverse the suffix starting at `k = 1` to obtain `"1205"`, then dial it.

| Step | From | To | Rotations |
| --- | --- | --- | --- |
| 1 | 0 | 1 | 1 |
| 2 | 1 | 2 | 1 |
| 3 | 2 | 0 | 2 |
| 4 | 0 | 5 | 5 |

The total is `1 + 1 + 2 + 5 = 9`, which is the minimum total number of rotations.

**Example 2:**

**Input:** n = 4, s = "2916"

**Output:** 12

**Explanation:**

Choose not to reverse a suffix and dial `"2916"`.

| Step | From | To | Rotations |
| --- | --- | --- | --- |
| 1 | 0 | 2 | 2 |
| 2 | 2 | 9 | 3 |
| 3 | 9 | 1 | 2 |
| 4 | 1 | 6 | 5 |

The total is `2 + 3 + 2 + 5 = 12`, which is the minimum total number of rotations.

**Example 3:**

**Input:** n = 4, s = "4219"

**Output:** 6

**Explanation:**

Reverse the suffix starting at `k = 0`, which reverses the entire string, to obtain `"9124"`, then dial it.

| Step | From | To | Rotations |
| --- | --- | --- | --- |
| 1 | 0 | 9 | 1 |
| 2 | 9 | 1 | 2 |
| 3 | 1 | 2 | 1 |
| 4 | 2 | 4 | 2 |

The total is `1 + 2 + 1 + 2 = 6`, which is the minimum total number of rotations.

**Constraints:**

- `1 <= n == s.length <= 105`​​​​​​​
- `s` consists only of digits `'0'` to `'9'`

## Hints

- The circular distance between two digits is symmetric, so reversing a suffix does not change the total cost of transitions inside that suffix.
- Only the transition entering the suffix changes: replace the distance from the preceding digit to `s[k]` with its distance to `s[n - 1]`. For `k == 0`, the preceding digit is the initial pointer position.

## Similar Questions

- [拨号的最少旋转次数 I](https://leetcode.cn/problems/minimum-rotations-to-dial-a-number-i/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def minRotations(self, n: int, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minRotations(int n, string s) {
        
    }
};
```
