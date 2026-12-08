---
id: "402"
slug: "remove-k-digits"
difficulty: "Medium"
category: "Algorithms"
tags: ["stack","greedy","string","monotonic-stack"]
ac_rate: 33.21708253265391
likes: 1188
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/remove-k-digits/"
leetcode_com_url: "https://leetcode.com/problems/remove-k-digits/"
---

# 402. 移掉 K 位数字 / Remove K Digits

## 中文题目

给你一个以字符串表示的非负整数 `num` 和一个整数 `k` ，移除这个数中的 `k` 位数字，使得剩下的数字最小。请你以字符串形式返回这个最小的数字。

**示例 1 ：**

```
输入：num = "1432219", k = 3
输出："1219"
解释：移除掉三个数字 4, 3, 和 2 形成一个新的最小的数字 1219 。
```

**示例 2 ：**

```
输入：num = "10200", k = 1
输出："200"
解释：移掉首位的 1 剩下的数字为 200. 注意输出不能有任何前导零。
```

**示例 3 ：**

```
输入：num = "10", k = 2
输出："0"
解释：从原数字移除所有的数字，剩余为空就是 0 。
```

**提示：**

- `1 <= k <= num.length <= 105`
- `num` 仅由若干位数字（0 - 9）组成
- 除了 **0** 本身之外，`num` 不含任何前导零

## English Statement

Given string num representing a non-negative integer `num`, and an integer `k`, return *the smallest possible integer after removing* `k` *digits from* `num`.

**Example 1:**

```
Input: num = "1432219", k = 3
Output: "1219"
Explanation: Remove the three digits 4, 3, and 2 to form the new number 1219 which is the smallest.
```

**Example 2:**

```
Input: num = "10200", k = 1
Output: "200"
Explanation: Remove the leading 1 and the number is 200. Note that the output must not contain leading zeroes.
```

**Example 3:**

```
Input: num = "10", k = 2
Output: "0"
Explanation: Remove all the digits from the number and it is left with nothing which is 0.
```

**Constraints:**

- `1 <= k <= num.length <= 105`
- `num` consists of only digits.
- `num` does not have any leading zeros except for the zero itself.

## Hints

_No hints available._

## Similar Questions

- [拼接最大数](https://leetcode.cn/problems/create-maximum-number/) (Hard)
- [单调递增的数字](https://leetcode.cn/problems/monotone-increasing-digits/) (Medium)
- [找出最具竞争力的子序列](https://leetcode.cn/problems/find-the-most-competitive-subsequence/) (Medium)
- [向数组中追加 K 个整数](https://leetcode.cn/problems/append-k-integers-with-minimal-sum/) (Medium)
- [移除指定数字得到的最大结果](https://leetcode.cn/problems/remove-digit-from-number-to-maximize-result/) (Easy)
- [生成特殊数字的最少操作](https://leetcode.cn/problems/minimum-operations-to-make-a-special-number/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string removeKdigits(string num, int k) {
        
    }
};
```
