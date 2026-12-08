---
id: "650"
slug: "2-keys-keyboard"
difficulty: "Medium"
category: "Algorithms"
tags: ["math","dynamic-programming"]
ac_rate: 58.02438289522998
likes: 588
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/2-keys-keyboard/"
leetcode_com_url: "https://leetcode.com/problems/2-keys-keyboard/"
---

# 650. 两个键的键盘 / 2 Keys Keyboard

## 中文题目

最初记事本上只有一个字符 `'A'` 。你每次可以对这个记事本进行两种操作：

- `Copy All`（复制全部）：复制这个记事本中的所有字符（不允许仅复制部分字符）。
- `Paste`（粘贴）：粘贴 **上一次** 复制的字符。

给你一个数字 `n` ，你需要使用最少的操作次数，在记事本上输出 **恰好** `n` 个 `'A'` 。返回能够打印出 `n` 个 `'A'` 的最少操作次数。

**示例 1：**

```
输入：3
输出：3
解释：
最初, 只有一个字符 'A'。
第 1 步, 使用 Copy All 操作。
第 2 步, 使用 Paste 操作来获得 'AA'。
第 3 步, 使用 Paste 操作来获得 'AAA'。
```

**示例 2：**

```
输入：n = 1
输出：0
```

**提示：**

- `1 <= n <= 1000`

## English Statement

There is only one character `'A'` on the screen of a notepad. You can perform one of two operations on this notepad for each step:

- Copy All: You can copy all the characters present on the screen (a partial copy is not allowed).
- Paste: You can paste the characters which are copied last time.

Given an integer `n`, return *the minimum number of operations to get the character* `'A'` *exactly* `n` *times on the screen*.

**Example 1:**

```
Input: n = 3
Output: 3
Explanation: Initially, we have one character 'A'.
In step 1, we use Copy All operation.
In step 2, we use Paste operation to get 'AA'.
In step 3, we use Paste operation to get 'AAA'.
```

**Example 2:**

```
Input: n = 1
Output: 0
```

**Constraints:**

- `1 <= n <= 1000`

## Hints

- How many characters may be there in the clipboard at the last step if n = 3? n = 7? n = 10? n = 24?

## Similar Questions

- [四个键的键盘](https://leetcode.cn/problems/4-keys-keyboard/) (Medium)
- [坏了的计算器](https://leetcode.cn/problems/broken-calculator/) (Medium)
- [使用质因数之和替换后可以取到的最小值](https://leetcode.cn/problems/smallest-value-after-replacing-with-sum-of-prime-factors/) (Medium)
- [数组乘积中的不同质因数数目](https://leetcode.cn/problems/distinct-prime-factors-of-product-of-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def minSteps(self, n: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minSteps(int n) {
        
    }
};
```
