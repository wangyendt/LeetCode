---
id: "2518"
slug: "number-of-great-partitions"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 42.437989317333724
likes: 51
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-great-partitions/"
leetcode_com_url: "https://leetcode.com/problems/number-of-great-partitions/"
---

# 2518. 好分区的数目 / Number of Great Partitions

## 中文题目

给你一个正整数数组 `nums` 和一个整数 `k` 。

**分区** 的定义是：将数组划分成两个有序的 **组** ，并满足每个元素 **恰好** 存在于 **某一个** 组中。如果分区中每个组的元素和都大于等于 `k` ，则认为分区是一个好分区。

返回 **不同** 的好分区的数目。由于答案可能很大，请返回对 `109 + 7` **取余** 后的结果。

如果在两个分区中，存在某个元素 `nums[i]` 被分在不同的组中，则认为这两个分区不同。

**示例 1：**

```
输入：nums = [1,2,3,4], k = 4
输出：6
解释：好分区的情况是 ([1,2,3], [4]), ([1,3], [2,4]), ([1,4], [2,3]), ([2,3], [1,4]), ([2,4], [1,3]) 和 ([4], [1,2,3]) 。
```

**示例 2：**

```
输入：nums = [3,3,3], k = 4
输出：0
解释：数组中不存在好分区。
```

**示例 3：**

```
输入：nums = [6,6], k = 2
输出：2
解释：可以将 nums[0] 放入第一个分区或第二个分区中。
好分区的情况是 ([6], [6]) 和 ([6], [6]) 。
```

**提示：**

- `1 <= nums.length, k <= 1000`
- `1 <= nums[i] <= 109`

## English Statement

You are given an array `nums` consisting of **positive** integers and an integer `k`.

**Partition** the array into two ordered **groups** such that each element is in exactly **one** group. A partition is called great if the **sum** of elements of each group is greater than or equal to `k`.

Return *the number of **distinct** great partitions*. Since the answer may be too large, return it **modulo** `109 + 7`.

Two partitions are considered distinct if some element `nums[i]` is in different groups in the two partitions.

**Example 1:**

```
Input: nums = [1,2,3,4], k = 4
Output: 6
Explanation: The great partitions are: ([1,2,3], [4]), ([1,3], [2,4]), ([1,4], [2,3]), ([2,3], [1,4]), ([2,4], [1,3]) and ([4], [1,2,3]).
```

**Example 2:**

```
Input: nums = [3,3,3], k = 4
Output: 0
Explanation: There are no great partitions for this array.
```

**Example 3:**

```
Input: nums = [6,6], k = 2
Output: 2
Explanation: We can either put nums[0] in the first partition or in the second partition.
The great partitions will be ([6], [6]) and ([6], [6]).
```

**Constraints:**

- `1 <= nums.length, k <= 1000`
- `1 <= nums[i] <= 109`

## Hints

- If the sum of the array is smaller than 2\*k, then it is impossible to find a great partition.
- Solve the reverse problem, that is, find the number of partitions where the sum of elements of at least one of the two groups is smaller than k.

## Similar Questions

- [分割回文串 II](https://leetcode.cn/problems/palindrome-partitioning-ii/) (Hard)
- [分割等和子集](https://leetcode.cn/problems/partition-equal-subset-sum/) (Medium)
- [求一个整数的惩罚数](https://leetcode.cn/problems/find-the-punishment-number-of-an-integer/) (Medium)
- [统计极差最大为 K 的分割方式数](https://leetcode.cn/problems/count-partitions-with-max-min-difference-at-most-k/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def countPartitions(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int countPartitions(vector<int>& nums, int k) {
        
    }
};
```
