---
id: "39"
slug: "combination-sum"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","backtracking"]
ac_rate: 74.01916177275686
likes: 3268
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/combination-sum/"
leetcode_com_url: "https://leetcode.com/problems/combination-sum/"
---

# 39. 组合总和 / Combination Sum

## 中文题目

给你一个 **无重复元素** 的整数数组 `candidates` 和一个目标整数 `target` ，找出 `candidates` 中可以使数字和为目标数 `target` 的 所有 **不同组合** ，并以列表形式返回。你可以按 **任意顺序** 返回这些组合。

`candidates` 中的 **同一个** 数字可以 **无限制重复被选取** 。如果至少一个数字的被选数量不同，则两种组合是不同的。

对于给定的输入，保证和为 `target` 的不同组合数少于 `150` 个。

**示例 1：**

```
输入：candidates = [2,3,6,7], target = 7
输出：[[2,2,3],[7]]
解释：
2 和 3 可以形成一组候选，2 + 2 + 3 = 7 。注意 2 可以使用多次。
7 也是一个候选， 7 = 7 。
仅有这两种组合。
```

**示例 2：**

```
输入: candidates = [2,3,5], target = 8
输出: [[2,2,2,2],[2,3,3],[3,5]]
```

**示例 3：**

```
输入: candidates = [2], target = 1
输出: []
```

**提示：**

- `1 <= candidates.length <= 30`
- `2 <= candidates[i] <= 40`
- `candidates` 的所有元素 **互不相同**
- `1 <= target <= 40`

## English Statement

Given an array of **distinct** integers `candidates` and a target integer `target`, return *a list of all **unique combinations** of* `candidates` *where the chosen numbers sum to* `target`*.* You may return the combinations in **any order**.

The **same** number may be chosen from `candidates` an **unlimited number of times**. Two combinations are unique if the frequency of at least one of the chosen numbers is different.

The test cases are generated such that the number of unique combinations that sum up to `target` is less than `150` combinations for the given input.

**Example 1:**

```
Input: candidates = [2,3,6,7], target = 7
Output: [[2,2,3],[7]]
Explanation:
2 and 3 are candidates, and 2 + 2 + 3 = 7. Note that 2 can be used multiple times.
7 is a candidate, and 7 = 7.
These are the only two combinations.
```

**Example 2:**

```
Input: candidates = [2,3,5], target = 8
Output: [[2,2,2,2],[2,3,3],[3,5]]
```

**Example 3:**

```
Input: candidates = [2], target = 1
Output: []
```

**Constraints:**

- `1 <= candidates.length <= 30`
- `2 <= candidates[i] <= 40`
- All elements of `candidates` are **distinct**.
- `1 <= target <= 40`

## Hints

_No hints available._

## Similar Questions

- [电话号码的字母组合](https://leetcode.cn/problems/letter-combinations-of-a-phone-number/) (Medium)
- [组合总和 II](https://leetcode.cn/problems/combination-sum-ii/) (Medium)
- [组合](https://leetcode.cn/problems/combinations/) (Medium)
- [组合总和 III](https://leetcode.cn/problems/combination-sum-iii/) (Medium)
- [因子的组合](https://leetcode.cn/problems/factor-combinations/) (Medium)
- [组合总和 Ⅳ](https://leetcode.cn/problems/combination-sum-iv/) (Medium)
- [达到总和的方法数量](https://leetcode.cn/problems/the-number-of-ways-to-make-the-sum/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> combinationSum(vector<int>& candidates, int target) {
        
    }
};
```
