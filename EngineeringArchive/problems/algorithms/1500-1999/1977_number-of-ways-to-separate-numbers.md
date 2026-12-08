---
id: "1977"
slug: "number-of-ways-to-separate-numbers"
difficulty: "Hard"
category: "Algorithms"
tags: ["string","dynamic-programming","prefix-sum"]
ac_rate: 24.985616832415552
likes: 51
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-ways-to-separate-numbers/"
leetcode_com_url: "https://leetcode.com/problems/number-of-ways-to-separate-numbers/"
---

# 1977. 划分数字的方案数 / Number of Ways to Separate Numbers

## 中文题目

你写下了若干 **正整数** ，并将它们连接成了一个字符串 `num` 。但是你忘记给这些数字之间加逗号了。你只记得这一列数字是 **非递减** 的且 **没有** 任何数字有前导 0 。

请你返回有多少种可能的 **正整数数组** 可以得到字符串 `num` 。由于答案可能很大，将结果对 `109 + 7` **取余** 后返回。

**示例 1：**

```
输入：num = "327"
输出：2
解释：以下为可能的方案：
3, 27
327
```

**示例 2：**

```
输入：num = "094"
输出：0
解释：不能有数字有前导 0 ，且所有数字均为正数。
```

**示例 3：**

```
输入：num = "0"
输出：0
解释：不能有数字有前导 0 ，且所有数字均为正数。
```

**提示：**

- `1 <= num.length <= 3500`
- `num` 只含有数字 `'0'` 到 `'9'` 。

## English Statement

You wrote down many **positive** integers in a string called `num`. However, you realized that you forgot to add commas to separate the different numbers. You remember that the list of integers was **non-decreasing** and that **no** integer had leading zeros.

Return *the **number of possible lists of integers** that you could have written down to get the string* `num`. Since the answer may be large, return it **modulo** `109 + 7`.

**Example 1:**

```
Input: num = "327"
Output: 2
Explanation: You could have written down the numbers:
3, 27
327
```

**Example 2:**

```
Input: num = "094"
Output: 0
Explanation: No numbers can have leading zeros and all numbers must be positive.
```

**Example 3:**

```
Input: num = "0"
Output: 0
Explanation: No numbers can have leading zeros and all numbers must be positive.
```

**Constraints:**

- `1 <= num.length <= 3500`
- `num` consists of digits `'0'` through `'9'`.

## Hints

- If we know the current number has d digits, how many digits can the previous number have?
- Is there a quick way of calculating the number of possibilities for the previous number if we know that it must have less than or equal to d digits? Try to do some pre-processing.

## Similar Questions

- [解码方法](https://leetcode.cn/problems/decode-ways/) (Medium)
- [解码方法 II](https://leetcode.cn/problems/decode-ways-ii/) (Hard)
- [恢复数组](https://leetcode.cn/problems/restore-the-array/) (Hard)
- [完美分割的方案数](https://leetcode.cn/problems/number-of-beautiful-partitions/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def numberOfCombinations(self, num: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numberOfCombinations(string num) {
        
    }
};
```
