---
id: "2222"
slug: "number-of-ways-to-select-buildings"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","dynamic-programming","prefix-sum"]
ac_rate: 53.41791488097764
likes: 75
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-ways-to-select-buildings/"
leetcode_com_url: "https://leetcode.com/problems/number-of-ways-to-select-buildings/"
---

# 2222. 选择建筑的方案数 / Number of Ways to Select Buildings

## 中文题目

给你一个下标从 **0** 开始的二进制字符串 `s` ，它表示一条街沿途的建筑类型，其中：

- `s[i] = '0'` 表示第 `i` 栋建筑是一栋办公楼，
- `s[i] = '1'` 表示第 `i` 栋建筑是一间餐厅。

作为市政厅的官员，你需要随机 **选择** 3 栋建筑。然而，为了确保多样性，选出来的 3 栋建筑 **相邻** 的两栋不能是同一类型。

- 比方说，给你 `s = "001101"` ，我们不能选择第 `1` ，`3` 和 `5` 栋建筑，因为得到的子序列是 `"011"` ，有相邻两栋建筑是同一类型，所以 **不合** 题意。

请你返回可以选择 3 栋建筑的 **有效方案数** 。

**示例 1：**

```
输入：s = "001101"
输出：6
解释：
以下下标集合是合法的：
- [0,2,4] ，从 "001101" 得到 "010"
- [0,3,4] ，从 "001101" 得到 "010"
- [1,2,4] ，从 "001101" 得到 "010"
- [1,3,4] ，从 "001101" 得到 "010"
- [2,4,5] ，从 "001101" 得到 "101"
- [3,4,5] ，从 "001101" 得到 "101"
没有别的合法选择，所以总共有 6 种方法。
```

**示例 2：**

```
输入：s = "11100"
输出：0
解释：没有任何符合题意的选择。
```

**提示：**

- `3 <= s.length <= 105`
- `s[i]` 要么是 `'0'` ，要么是 `'1'` 。

## English Statement

You are given a **0-indexed** binary string `s` which represents the types of buildings along a street where:

- `s[i] = '0'` denotes that the `ith` building is an office and
- `s[i] = '1'` denotes that the `ith` building is a restaurant.

As a city official, you would like to **select** 3 buildings for random inspection. However, to ensure variety, **no two consecutive** buildings out of the **selected** buildings can be of the same type.

- For example, given `s = "001101"`, we cannot select the `1st`, `3rd`, and `5th` buildings as that would form `"011"` which is **not** allowed due to having two consecutive buildings of the same type.

Return *the **number of valid ways** to select 3 buildings.*

**Example 1:**

```
Input: s = "001101"
Output: 6
Explanation: 
The following sets of indices selected are valid:
- [0,2,4] from "001101" forms "010"
- [0,3,4] from "001101" forms "010"
- [1,2,4] from "001101" forms "010"
- [1,3,4] from "001101" forms "010"
- [2,4,5] from "001101" forms "101"
- [3,4,5] from "001101" forms "101"
No other selection is valid. Thus, there are 6 total ways.
```

**Example 2:**

```
Input: s = "11100"
Output: 0
Explanation: It can be shown that there are no valid selections.
```

**Constraints:**

- `3 <= s.length <= 105`
- `s[i]` is either `'0'` or `'1'`.

## Hints

- There are only 2 valid patterns: ‘101’ and ‘010’. Think about how we can construct these 2 patterns from smaller patterns.
- Count the number of subsequences of the form ‘01’ or ‘10’ first. Let n01\[i\] be the number of ‘01’ subsequences that exist in the prefix of s up to the ith building. How can you compute n01\[i\]?
- Let n0\[i\] and n1\[i\] be the number of ‘0’s and ‘1’s that exists in the prefix of s up to i respectively. Then n01\[i\] = n01\[i – 1\] if s\[i\] == ‘0’, otherwise n01\[i\] = n01\[i – 1\] + n0\[i – 1\].
- The same logic applies to building the n10 array and subsequently the n101 and n010 arrays for the number of ‘101’ and ‘010‘ subsequences.

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numberOfWays(self, s: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    long long numberOfWays(string s) {
        
    }
};
```
