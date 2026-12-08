---
id: "LCR 082"
slug: "4sjJUc"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","backtracking"]
ac_rate: 65.55468409586057
likes: 64
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/4sjJUc/"
leetcode_com_url: "https://leetcode.com/problems/4sjJUc/"
---

# LCR 082. 组合总和 II

## 中文题目

给定一个可能有重复数字的整数数组 `candidates` 和一个目标数 `target` ，找出 `candidates` 中所有可以使数字和为 `target` 的组合。

`candidates` 中的每个数字在每个组合中只能使用一次，解集不能包含重复的组合。

**示例 1：**

```
输入：candidates = [10,1,2,7,6,1,5], target = 8
输出：
[
[1,1,6],
[1,2,5],
[1,7],
[2,6]
]
```

**示例 2：**

```
输入：candidates = [2,5,2,1,2], target = 5
输出：
[
[1,2,2],
[5]
]
```

**提示：**

- `1 <= candidates.length <= 100`
- `1 <= candidates[i] <= 50`
- `1 <= target <= 30`

注意：本题与主站 40 题相同： [https://leetcode.cn/problems/combination-sum-ii/](https://leetcode.cn/problems/combination-sum-ii/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> combinationSum2(vector<int>& candidates, int target) {

    }
};
```
