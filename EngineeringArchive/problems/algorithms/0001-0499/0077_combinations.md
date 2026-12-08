---
id: "77"
slug: "combinations"
difficulty: "Medium"
category: "Algorithms"
tags: ["backtracking"]
ac_rate: 77.44999503718435
likes: 1891
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/combinations/"
leetcode_com_url: "https://leetcode.com/problems/combinations/"
---

# 77. 组合 / Combinations

## 中文题目

给定两个整数 `n` 和 `k`，返回范围 `[1, n]` 中所有可能的 `k` 个数的组合。

你可以按 **任何顺序** 返回答案。

**示例 1：**

```
输入：n = 4, k = 2
输出：
[
  [2,4],
  [3,4],
  [2,3],
  [1,2],
  [1,3],
  [1,4],
]
```

**示例 2：**

```
输入：n = 1, k = 1
输出：[[1]]
```

**提示：**

- `1 <= n <= 20`
- `1 <= k <= n`

## English Statement

Given two integers `n` and `k`, return *all possible combinations of* `k` *numbers chosen from the range* `[1, n]`.

You may return the answer in **any order**.

**Example 1:**

```
Input: n = 4, k = 2
Output: [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]]
Explanation: There are 4 choose 2 = 6 total combinations.
Note that combinations are unordered, i.e., [1,2] and [2,1] are considered to be the same combination.
```

**Example 2:**

```
Input: n = 1, k = 1
Output: [[1]]
Explanation: There is 1 choose 1 = 1 total combination.
```

**Constraints:**

- `1 <= n <= 20`
- `1 <= k <= n`

## Hints

_No hints available._

## Similar Questions

- [组合总和](https://leetcode.cn/problems/combination-sum/) (Medium)
- [全排列](https://leetcode.cn/problems/permutations/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def combine(self, n: int, k: int) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> combine(int n, int k) {
        
    }
};
```
