---
id: "2615"
slug: "sum-of-distances"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","prefix-sum"]
ac_rate: 50.72068007503621
likes: 79
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/sum-of-distances/"
leetcode_com_url: "https://leetcode.com/problems/sum-of-distances/"
---

# 2615. 等值距离和 / Sum of Distances

## 中文题目

给你一个下标从 **0** 开始的整数数组 `nums`。

现有一个长度等于 `nums.length` 的数组 `arr` 。对于满足 `nums[j] == nums[i]` 且 `j != i` 的所有 `j` ，`arr[i]` 等于所有 `|i - j|` 之和。如果不存在这样的 `j` ，则令 `arr[i]` 等于 `0` 。

返回数组 `arr` *。*

**示例 1：**

```
输入：nums = [1,3,1,1,2]
输出：[5,0,3,4,0]
解释：
i = 0 ，nums[0] == nums[2] 且 nums[0] == nums[3] 。因此，arr[0] = |0 - 2| + |0 - 3| = 5 。 
i = 1 ，arr[1] = 0 因为不存在值等于 3 的其他下标。
i = 2 ，nums[2] == nums[0] 且 nums[2] == nums[3] 。因此，arr[2] = |2 - 0| + |2 - 3| = 3 。
i = 3 ，nums[3] == nums[0] 且 nums[3] == nums[2] 。因此，arr[3] = |3 - 0| + |3 - 2| = 4 。 
i = 4 ，arr[4] = 0 因为不存在值等于 2 的其他下标。
```

**示例 2：**

```
输入：nums = [0,5,3]
输出：[0,0,0]
解释：因为 nums 中的元素互不相同，对于所有 i ，都有 arr[i] = 0 。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

**注意：**本题与 [2121. 相同元素的间隔之和](https://leetcode.cn/problems/intervals-between-identical-elements/) 相同。

## English Statement

You are given a **0-indexed** integer array `nums`.

There exists an array `arr` of length `nums.length`, where `arr[i]` is the sum of `|i - j|` over all `j` such that `nums[j] == nums[i]` and `j != i`. If there is no such `j`, set `arr[i]` to be 0.

Return the array `arr`.

**Example 1:**

```
Input: nums = [1,3,1,1,2]
Output: [5,0,3,4,0]
Explanation: 
When i = 0, nums[0] == nums[2] and nums[0] == nums[3]. Therefore, arr[0] = |0 - 2| + |0 - 3| = 5. 
When i = 1, arr[1] = 0 because there is no other index with value 3.
When i = 2, nums[2] == nums[0] and nums[2] == nums[3]. Therefore, arr[2] = |2 - 0| + |2 - 3| = 3. 
When i = 3, nums[3] == nums[0] and nums[3] == nums[2]. Therefore, arr[3] = |3 - 0| + |3 - 2| = 4. 
When i = 4, arr[4] = 0 because there is no other index with value 2. 

```

**Example 2:**

```
Input: nums = [0,5,3]
Output: [0,0,0]
Explanation: Since each element in nums is distinct, arr[i] = 0 for all i.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

**Note:** This question is the same as [2121: Intervals Between Identical Elements.](https://leetcode.com/problems/intervals-between-identical-elements/description/)

## Hints

- Can we use the prefix sum here?
- For each number x, collect all the indices where x occurs, and calculate the prefix sum of the array.
- For each occurrence of x, the indices to the right will be regular subtraction while the indices to the left will be reversed subtraction.

## Similar Questions

- [删除有序数组中的重复项](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/) (Easy)
- [数组中重复的数据](https://leetcode.cn/problems/find-all-duplicates-in-an-array/) (Medium)
- [使数组元素全部相等的最少操作次数](https://leetcode.cn/problems/minimum-operations-to-make-all-array-elements-equal/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<long long> distance(vector<int>& nums) {
        
    }
};
```
