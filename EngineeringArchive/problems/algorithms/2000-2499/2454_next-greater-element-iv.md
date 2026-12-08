---
id: "2454"
slug: "next-greater-element-iv"
difficulty: "Hard"
category: "Algorithms"
tags: ["stack","array","binary-search","sorting","monotonic-stack","heap-priority-queue"]
ac_rate: 54.97567681895093
likes: 161
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/next-greater-element-iv/"
leetcode_com_url: "https://leetcode.com/problems/next-greater-element-iv/"
---

# 2454. 下一个更大元素 IV / Next Greater Element IV

## 中文题目

给你一个下标从 **0** 开始的非负整数数组 `nums` 。对于 `nums` 中每一个整数，你必须找到对应元素的 **第二大** 整数。

如果 `nums[j]` 满足以下条件，那么我们称它为 `nums[i]` 的 **第二大** 整数：

- `j > i`
- `nums[j] > nums[i]`
- 恰好存在 **一个** `k` 满足 `i < k < j` 且 `nums[k] > nums[i]` 。

如果不存在 `nums[j]` ，那么第二大整数为 `-1` 。

- 比方说，数组 `[1, 2, 4, 3]` 中，`1` 的第二大整数是 `4` ，`2` 的第二大整数是 `3` ，`3` 和 `4` 的第二大整数是 `-1` 。

请你返回一个整数数组 `answer` ，其中 `answer[i]`是 `nums[i]` 的第二大整数。

**示例 1：**

```
输入：nums = [2,4,0,9,6]
输出：[9,6,6,-1,-1]
解释：
下标为 0 处：2 的右边，4 是大于 2 的第一个整数，9 是第二个大于 2 的整数。
下标为 1 处：4 的右边，9 是大于 4 的第一个整数，6 是第二个大于 4 的整数。
下标为 2 处：0 的右边，9 是大于 0 的第一个整数，6 是第二个大于 0 的整数。
下标为 3 处：右边不存在大于 9 的整数，所以第二大整数为 -1 。
下标为 4 处：右边不存在大于 6 的整数，所以第二大整数为 -1 。
所以我们返回 [9,6,6,-1,-1] 。
```

**示例 2：**

```
输入：nums = [3,3]
输出：[-1,-1]
解释：
由于每个数右边都没有更大的数，所以我们返回 [-1,-1] 。
```

**提示：**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## English Statement

You are given a **0-indexed** array of non-negative integers `nums`. For each integer in `nums`, you must find its respective **second greater** integer.

The **second greater** integer of `nums[i]` is `nums[j]` such that:

- `j > i`
- `nums[j] > nums[i]`
- There exists **exactly one** index `k` such that `nums[k] > nums[i]` and `i < k < j`.

If there is no such `nums[j]`, the second greater integer is considered to be `-1`.

- For example, in the array `[1, 2, 4, 3]`, the second greater integer of `1` is `4`, `2` is `3`, and that of `3` and `4` is `-1`.

Return *an integer array* `answer`*, where* `answer[i]` *is the second greater integer of* `nums[i]`*.*

**Example 1:**

```
Input: nums = [2,4,0,9,6]
Output: [9,6,6,-1,-1]
Explanation:
0th index: 4 is the first integer greater than 2, and 9 is the second integer greater than 2, to the right of 2.
1st index: 9 is the first, and 6 is the second integer greater than 4, to the right of 4.
2nd index: 9 is the first, and 6 is the second integer greater than 0, to the right of 0.
3rd index: There is no integer greater than 9 to its right, so the second greater integer is considered to be -1.
4th index: There is no integer greater than 6 to its right, so the second greater integer is considered to be -1.
Thus, we return [9,6,6,-1,-1].
```

**Example 2:**

```
Input: nums = [3,3]
Output: [-1,-1]
Explanation:
We return [-1,-1] since neither integer has any integer greater than it.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `0 <= nums[i] <= 109`

## Hints

- Move forward in nums and store the value in a non-increasing stack for the first greater value.
- Move the value in the stack to an ordered data structure for the second greater value.
- Move value from the ordered data structure for the answer.

## Similar Questions

- [下一个更大元素 I](https://leetcode.cn/problems/next-greater-element-i/) (Easy)
- [将每个元素替换为右侧最大元素](https://leetcode.cn/problems/replace-elements-with-greatest-element-on-right-side/) (Easy)
- [操作使得分最大](https://leetcode.cn/problems/apply-operations-to-maximize-score/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def secondGreaterElement(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> secondGreaterElement(vector<int>& nums) {
        
    }
};
```
