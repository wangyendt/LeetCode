---
id: "60"
slug: "permutation-sequence"
difficulty: "Hard"
category: "Algorithms"
tags: ["recursion","math"]
ac_rate: 54.898224452978944
likes: 908
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/permutation-sequence/"
leetcode_com_url: "https://leetcode.com/problems/permutation-sequence/"
---

# 60. 排列序列 / Permutation Sequence

## 中文题目

给出集合 `[1,2,3,...,n]`，其所有元素共有 `n!` 种排列。

按大小顺序列出所有排列情况，并一一标记，当 `n = 3` 时, 所有排列如下：

1. `"123"`
2. `"132"`
3. `"213"`
4. `"231"`
5. `"312"`
6. `"321"`

给定 `n` 和 `k`，返回第 `k` 个排列。

**示例 1：**

```
输入：n = 3, k = 3
输出："213"
```

**示例 2：**

```
输入：n = 4, k = 9
输出："2314"
```

**示例 3：**

```
输入：n = 3, k = 1
输出："123"
```

**提示：**

- `1 <= n <= 9`
- `1 <= k <= n!`

## English Statement

The set `[1, 2, 3, ..., n]` contains a total of `n!` unique permutations.

By listing and labeling all of the permutations in order, we get the following sequence for `n = 3`:

1. `"123"`
2. `"132"`
3. `"213"`
4. `"231"`
5. `"312"`
6. `"321"`

Given `n` and `k`, return the `kth` permutation sequence.

**Example 1:**

```
Input: n = 3, k = 3
Output: "213"
```

**Example 2:**

```
Input: n = 4, k = 9
Output: "2314"
```

**Example 3:**

```
Input: n = 3, k = 1
Output: "123"
```

**Constraints:**

- `1 <= n <= 9`
- `1 <= k <= n!`

## Hints

_No hints available._

## Similar Questions

- [下一个排列](https://leetcode.cn/problems/next-permutation/) (Medium)
- [全排列](https://leetcode.cn/problems/permutations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getPermutation(self, n: int, k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string getPermutation(int n, int k) {
        
    }
};
```
