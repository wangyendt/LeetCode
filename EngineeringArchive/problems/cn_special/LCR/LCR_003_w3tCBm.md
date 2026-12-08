---
id: "LCR 003"
slug: "w3tCBm"
difficulty: "Easy"
category: "Algorithms"
tags: ["bit-manipulation","dynamic-programming"]
ac_rate: 78.3136660068043
likes: 165
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/w3tCBm/"
leetcode_com_url: "https://leetcode.com/problems/w3tCBm/"
---

# LCR 003. 比特位计数

## 中文题目

给定一个非负整数 `n` ，请计算 `0` 到 `n` 之间的每个数字的二进制表示中 1 的个数，并输出一个数组。

**示例 1:**

```
输入: n = 2
输出: [0,1,1]
解释: 
0 --> 0
1 --> 1
2 --> 10
```

**示例 2:**

```
输入: n = 5
输出: [0,1,1,2,1,2]
解释:
0 --> 0
1 --> 1
2 --> 10
3 --> 11
4 --> 100
5 --> 101
```

**说明 :**

- `0 <= n <= 105`

**进阶:**

- 给出时间复杂度为 `O(n*sizeof(integer))` 的解答非常容易。但你可以在线性时间 `O(n)` 内用一趟扫描做到吗？
- 要求算法的空间复杂度为 `O(n)` 。
- 你能进一步完善解法吗？要求在C++或任何其他语言中不使用任何内置函数（如 C++ 中的 `__builtin_popcount` ）来执行此操作。

注意：本题与主站 338 题相同：[https://leetcode.cn/problems/counting-bits/](https://leetcode.cn/problems/counting-bits/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def countBits(self, n: int) -> List[int]:
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> countBits(int n) {

    }
};
```
