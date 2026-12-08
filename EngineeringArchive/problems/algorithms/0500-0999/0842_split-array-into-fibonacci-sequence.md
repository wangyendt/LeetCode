---
id: "842"
slug: "split-array-into-fibonacci-sequence"
difficulty: "Medium"
category: "Algorithms"
tags: ["string","backtracking"]
ac_rate: 48.36214569569632
likes: 312
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/split-array-into-fibonacci-sequence/"
leetcode_com_url: "https://leetcode.com/problems/split-array-into-fibonacci-sequence/"
---

# 842. 将数组拆分成斐波那契序列 / Split Array into Fibonacci Sequence

## 中文题目

给定一个数字字符串 `num`，比如 `"123456579"`，我们可以将它分成「斐波那契式」的序列 `[123, 456, 579]`。

形式上，**斐波那契式** 序列是一个非负整数列表 `f`，且满足：

- `0 <= f[i] < 231` ，（也就是说，每个整数都符合 **32 位** 有符号整数类型）
- `f.length >= 3`
- 对于所有的`0 <= i < f.length - 2`，都有 `f[i] + f[i + 1] = f[i + 2]`

另外，请注意，将字符串拆分成小块时，每个块的数字一定不要以零开头，除非这个块是数字 `0` 本身。

返回从 `num` 拆分出来的任意一组斐波那契式的序列块，如果不能拆分则返回 `[]`。

**示例 1：**

```
输入：num = "1101111"
输出：[11,0,11,11]
解释：输出 [110,1,111] 也可以。
```

**示例 2：**

```
输入: num = "112358130"
输出: []
解释: 无法拆分。
```

**示例 3：**

```
输入："0123"
输出：[]
解释：每个块的数字不能以零开头，因此 "01"，"2"，"3" 不是有效答案。
```

**提示：**

- `1 <= num.length <= 200`
- `num` 中只含有数字

## English Statement

You are given a string of digits `num`, such as `"123456579"`. We can split it into a Fibonacci-like sequence `[123, 456, 579]`.

Formally, a **Fibonacci-like** sequence is a list `f` of non-negative integers such that:

- `0 <= f[i] < 231`, (that is, each integer fits in a **32-bit** signed integer type),
- `f.length >= 3`, and
- `f[i] + f[i + 1] == f[i + 2]` for all `0 <= i < f.length - 2`.

Note that when splitting the string into pieces, each piece must not have extra leading zeroes, except if the piece is the number `0` itself.

Return any Fibonacci-like sequence split from `num`, or return `[]` if it cannot be done.

**Example 1:**

```
Input: num = "1101111"
Output: [11,0,11,11]
Explanation: The output [110, 1, 111] would also be accepted.
```

**Example 2:**

```
Input: num = "112358130"
Output: []
Explanation: The task is impossible.
```

**Example 3:**

```
Input: num = "0123"
Output: []
Explanation: Leading zeroes are not allowed, so "01", "2", "3" is not valid.
```

**Constraints:**

- `1 <= num.length <= 200`
- `num` contains only digits.

## Hints

_No hints available._

## Similar Questions

- [累加数](https://leetcode.cn/problems/additive-number/) (Medium)
- [斐波那契数](https://leetcode.cn/problems/fibonacci-number/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def splitIntoFibonacci(self, num: str) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> splitIntoFibonacci(string num) {
        
    }
};
```
