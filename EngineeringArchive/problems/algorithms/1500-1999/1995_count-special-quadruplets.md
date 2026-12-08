---
id: "1995"
slug: "count-special-quadruplets"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","hash-table","enumeration"]
ac_rate: 67.8284718452704
likes: 160
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/count-special-quadruplets/"
leetcode_com_url: "https://leetcode.com/problems/count-special-quadruplets/"
---

# 1995. 统计特殊四元组 / Count Special Quadruplets

## 中文题目

给你一个 **下标从 0 开始** 的整数数组 `nums` ，返回满足下述条件的 **不同** 四元组 `(a, b, c, d)` 的 **数目** ：

- `nums[a] + nums[b] + nums[c] == nums[d]` ，且
- `a < b < c < d`

**示例 1：**

```
输入：nums = [1,2,3,6]
输出：1
解释：满足要求的唯一一个四元组是 (0, 1, 2, 3) 因为 1 + 2 + 3 == 6 。
```

**示例 2：**

```
输入：nums = [3,3,6,4,5]
输出：0
解释：[3,3,6,4,5] 中不存在满足要求的四元组。
```

**示例 3：**

```
输入：nums = [1,1,1,3,5]
输出：4
解释：满足要求的 4 个四元组如下：
- (0, 1, 2, 3): 1 + 1 + 1 == 3
- (0, 1, 3, 4): 1 + 1 + 3 == 5
- (0, 2, 3, 4): 1 + 1 + 3 == 5
- (1, 2, 3, 4): 1 + 1 + 3 == 5
```

**提示：**

- `4 <= nums.length <= 50`
- `1 <= nums[i] <= 100`

## English Statement

Given a **0-indexed** integer array `nums`, return *the number of **distinct** quadruplets* `(a, b, c, d)` *such that:*

- `nums[a] + nums[b] + nums[c] == nums[d]`, and
- `a < b < c < d`

**Example 1:**

```
Input: nums = [1,2,3,6]
Output: 1
Explanation: The only quadruplet that satisfies the requirement is (0, 1, 2, 3) because 1 + 2 + 3 == 6.
```

**Example 2:**

```
Input: nums = [3,3,6,4,5]
Output: 0
Explanation: There are no such quadruplets in [3,3,6,4,5].
```

**Example 3:**

```
Input: nums = [1,1,1,3,5]
Output: 4
Explanation: The 4 quadruplets that satisfy the requirement are:
- (0, 1, 2, 3): 1 + 1 + 1 == 3
- (0, 1, 3, 4): 1 + 1 + 3 == 5
- (0, 2, 3, 4): 1 + 1 + 3 == 5
- (1, 2, 3, 4): 1 + 1 + 3 == 5
```

**Constraints:**

- `4 <= nums.length <= 50`
- `1 <= nums[i] <= 100`

## Hints

- N is very small, how can we use that?
- Can we check every possible quadruplet?

## Similar Questions

- [四数之和](https://leetcode.cn/problems/4sum/) (Medium)
- [递增的三元子序列](https://leetcode.cn/problems/increasing-triplet-subsequence/) (Medium)
- [统计好三元组](https://leetcode.cn/problems/count-good-triplets/) (Easy)
- [统计上升四元组](https://leetcode.cn/problems/count-increasing-quadruplets/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def countQuadruplets(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countQuadruplets(vector<int>& nums) {
        
    }
};
```
