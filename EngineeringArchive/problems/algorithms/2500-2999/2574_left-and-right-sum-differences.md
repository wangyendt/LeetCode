---
id: "2574"
slug: "left-and-right-sum-differences"
difficulty: "Easy"
category: "Algorithms"
tags: ["array","prefix-sum"]
ac_rate: 84.98655641967099
likes: 40
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/left-and-right-sum-differences/"
leetcode_com_url: "https://leetcode.com/problems/left-and-right-sum-differences/"
---

# 2574. 左右元素和的差值 / Left and Right Sum Differences

## 中文题目

给你一个下标从 **0** 开始的长度为 `n` 的整数数组 `nums`。

定义两个数组 `leftSum` 和 `rightSum`，其中：

- `leftSum[i]` 是数组 `nums` 中下标 `i` 左侧元素之和。如果不存在对应的元素，`leftSum[i] = 0` 。
- `rightSum[i]` 是数组 `nums` 中下标 `i` 右侧元素之和。如果不存在对应的元素，`rightSum[i] = 0` 。

返回长度为 `n` 数组 `answer`，其中 `answer[i] = |leftSum[i] - rightSum[i]|`。

**示例 1：**

```
输入：nums = [10,4,8,3]
输出：[15,1,11,22]
解释：数组 leftSum 为 [0,10,14,22] 且数组 rightSum 为 [15,11,3,0] 。
数组 answer 为 [|0 - 15|,|10 - 11|,|14 - 3|,|22 - 0|] = [15,1,11,22] 。
```

**示例 2：**

```
输入：nums = [1]
输出：[0]
解释：数组 leftSum 为 [0] 且数组 rightSum 为 [0] 。
数组 answer 为 [|0 - 0|] = [0] 。
```

**提示：**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 105`

## English Statement

You are given a **0-indexed** integer array `nums` of size `n`.

Define two arrays `leftSum` and `rightSum` where:

- `leftSum[i]` is the sum of elements to the left of the index `i` in the array `nums`. If there is no such element, `leftSum[i] = 0`.
- `rightSum[i]` is the sum of elements to the right of the index `i` in the array `nums`. If there is no such element, `rightSum[i] = 0`.

Return an integer array `answer` of size `n` where `answer[i] = |leftSum[i] - rightSum[i]|`.

**Example 1:**

```
Input: nums = [10,4,8,3]
Output: [15,1,11,22]
Explanation: The array leftSum is [0,10,14,22] and the array rightSum is [15,11,3,0].
The array answer is [|0 - 15|,|10 - 11|,|14 - 3|,|22 - 0|] = [15,1,11,22].
```

**Example 2:**

```
Input: nums = [1]
Output: [0]
Explanation: The array leftSum is [0] and the array rightSum is [0].
The array answer is [|0 - 0|] = [0].
```

**Constraints:**

- `1 <= nums.length <= 1000`
- `1 <= nums[i] <= 105`

## Hints

- For each index i, maintain two variables leftSum and rightSum.
- Iterate on the range j: \[0 … i - 1\] and add nums\[j\] to the leftSum and similarly iterate on the range j: \[i + 1 … nums.length - 1\] and add nums\[j\] to the rightSum.

## Similar Questions

- [寻找数组的中心下标](https://leetcode.cn/problems/find-pivot-index/) (Easy)
- [找到数组的中间位置](https://leetcode.cn/problems/find-the-middle-index-in-array/) (Easy)
- [找出不同元素数目差数组](https://leetcode.cn/problems/find-the-distinct-difference-array/) (Easy)
- [K 秒后第 N 个元素的值](https://leetcode.cn/problems/find-the-n-th-value-after-k-seconds/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def leftRightDifference(self, nums: List[int]) -> List[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> leftRightDifference(vector<int>& nums) {
        
    }
};
```
