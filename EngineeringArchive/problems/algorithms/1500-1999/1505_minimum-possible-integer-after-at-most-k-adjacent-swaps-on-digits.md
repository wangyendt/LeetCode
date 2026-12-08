---
id: "1505"
slug: "minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits"
difficulty: "Hard"
category: "Algorithms"
tags: ["greedy","binary-indexed-tree","segment-tree","string"]
ac_rate: 43.3079662081966
likes: 95
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/"
leetcode_com_url: "https://leetcode.com/problems/minimum-possible-integer-after-at-most-k-adjacent-swaps-on-digits/"
---

# 1505. 最多 K 次交换相邻数位后得到的最小整数 / Minimum Possible Integer After at Most K Adjacent Swaps On Digits

## 中文题目

给定一个字符串 `num` 表示非常大的整数和一个整数 `k`。你可以交换这个整数相邻数位的数字 **最多** `k` 次。

请你返回你能得到的最小整数，并以字符串形式返回。

**示例 1：**

![](https://assets.leetcode.com/uploads/2020/06/17/q4_1.jpg)

```
输入：num = "4321", k = 4
输出："1342"
解释：4321 通过 4 次交换相邻数位得到最小整数的步骤如上图所示。
```

**示例 2：**

```
输入：num = "100", k = 1
输出："010"
解释：输出可以包含前导 0 ，但输入保证不会有前导 0 。
```

**示例 3：**

```
输入：num = "36789", k = 1000
输出："36789"
解释：不需要做任何交换。
```

**提示：**

- `1 <= num.length <= 3 * 104`
- `num` 只包含 **数字** 且不含有 **前导 0** 。
- `1 <= k <= 109`

## English Statement

You are given a string `num` representing **the digits** of a very large integer and an integer `k`. You are allowed to swap any two adjacent digits of the integer **at most** `k` times.

Return *the minimum integer you can obtain also as a string*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2020/06/17/q4_1.jpg)

```
Input: num = "4321", k = 4
Output: "1342"
Explanation: The steps to obtain the minimum integer from 4321 with 4 adjacent swaps are shown.
```

**Example 2:**

```
Input: num = "100", k = 1
Output: "010"
Explanation: It's ok for the output to have leading zeros, but the input is guaranteed not to have any leading zeros.
```

**Example 3:**

```
Input: num = "36789", k = 1000
Output: "36789"
Explanation: We can keep the number without any swaps.
```

**Constraints:**

- `1 <= num.length <= 3 * 104`
- `num` consists of only **digits** and does not contain **leading zeros**.
- `1 <= k <= 109`

## Hints

- We want to make the smaller digits the most significant digits in the number.
- For each index i, check the smallest digit in a window of size k and append it to the answer. Update the indices of all digits in this range accordingly.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minInteger(self, num: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string minInteger(string num, int k) {
        
    }
};
```
