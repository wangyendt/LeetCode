---
id: "LCR 102"
slug: "YaVDxD"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming","backtracking"]
ac_rate: 56.39676904537016
likes: 91
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/YaVDxD/"
leetcode_com_url: "https://leetcode.com/problems/YaVDxD/"
---

# LCR 102. 目标和

## 中文题目

给定一个正整数数组 `nums` 和一个整数 `target` 。

向数组中的每个整数前添加 `'+'` 或 `'-'` ，然后串联起所有整数，可以构造一个 **表达式** ：

- 例如，`nums = [2, 1]` ，可以在 `2` 之前添加 `'+'` ，在 `1` 之前添加 `'-'` ，然后串联起来得到表达式 `"+2-1"` 。

返回可以通过上述方法构造的、运算结果等于 `target` 的不同 **表达式** 的数目。

**示例 1：**

```
输入：nums = [1,1,1,1,1], target = 3
输出：5
解释：一共有 5 种方法让最终目标和为 3 。
-1 + 1 + 1 + 1 + 1 = 3
+1 - 1 + 1 + 1 + 1 = 3
+1 + 1 - 1 + 1 + 1 = 3
+1 + 1 + 1 - 1 + 1 = 3
+1 + 1 + 1 + 1 - 1 = 3
```

**示例 2：**

```
输入：nums = [1], target = 1
输出：1
```

**提示：**

- `1 <= nums.length <= 20`
- `0 <= nums[i] <= 1000`
- `0 <= sum(nums[i]) <= 1000`
- `-1000 <= target <= 1000`

注意：本题与主站 494 题相同： [https://leetcode.cn/problems/target-sum/](https://leetcode.cn/problems/target-sum/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findTargetSumWays(vector<int>& nums, int target) {

    }
};
```
