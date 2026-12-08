---
id: "2566"
slug: "maximum-difference-by-remapping-a-digit"
difficulty: "Easy"
category: "Algorithms"
tags: ["greedy","math"]
ac_rate: 68.94645711241343
likes: 42
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-difference-by-remapping-a-digit/"
leetcode_com_url: "https://leetcode.com/problems/maximum-difference-by-remapping-a-digit/"
---

# 2566. 替换一个数字后的最大差值 / Maximum Difference by Remapping a Digit

## 中文题目

给你一个整数 `num` 。你知道 Danny Mittal 会偷偷将 `0` 到 `9` 中的一个数字 **替换** 成另一个数字。

请你返回将 `num` 中 **恰好一个** 数字进行替换后，得到的最大值和最小值的差为多少。

**注意：**

- 当 Danny 将一个数字 `d1` 替换成另一个数字 `d2` 时，Danny 需要将 `num` 中所有 `d1` 都替换成 `d2` 。
- Danny 可以将一个数字替换成它自己，也就是说 `num` 可以不变。
- Danny 可以将数字分别替换成两个不同的数字分别得到最大值和最小值。
- 替换后得到的数字可以包含前导 0 。
- Danny Mittal 获得周赛 326 前 10 名，让我们恭喜他。

**示例 1：**

```
输入：num = 11891
输出：99009
解释：
为了得到最大值，我们将数字 1 替换成数字 9 ，得到 99899 。
为了得到最小值，我们将数字 1 替换成数字 0 ，得到 890 。
两个数字的差值为 99009 。
```

**示例 2：**

```
输入：num = 90
输出：99
解释：
可以得到的最大值是 99（将 0 替换成 9），最小值是 0（将 9 替换成 0）。
所以我们得到 99 。
```

**提示：**

- `1 <= num <= 108`

## English Statement

You are given an integer `num`. You know that Bob will sneakily **remap** one of the `10` possible digits (`0` to `9`) to another digit.

Return *the difference between the maximum and minimum values Bob can make by remapping **exactly** **one** digit in* `num`.

**Notes:**

- When Bob remaps a digit d1 to another digit d2, Bob replaces all occurrences of `d1` in `num` with `d2`.
- Bob can remap a digit to itself, in which case `num` does not change.
- Bob can remap different digits for obtaining minimum and maximum values respectively.
- The resulting number after remapping can contain leading zeroes.

**Example 1:**

```
Input: num = 11891
Output: 99009
Explanation: 
To achieve the maximum value, Bob can remap the digit 1 to the digit 9 to yield 99899.
To achieve the minimum value, Bob can remap the digit 1 to the digit 0, yielding 890.
The difference between these two numbers is 99009.
```

**Example 2:**

```
Input: num = 90
Output: 99
Explanation:
The maximum value that can be returned by the function is 99 (if 0 is replaced by 9) and the minimum value that can be returned by the function is 0 (if 9 is replaced by 0).
Thus, we return 99.
```

**Constraints:**

- `1 <= num <= 108`

## Hints

- Try to remap the first non-nine digit to 9 to obtain the maximum number.
- Try to remap the first non-zero digit to 0 to obtain the minimum number.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def minMaxDifference(self, num: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int minMaxDifference(int num) {
        
    }
};
```
