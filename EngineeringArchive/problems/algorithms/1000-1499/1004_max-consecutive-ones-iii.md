---
id: "1004"
slug: "max-consecutive-ones-iii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","binary-search","prefix-sum","sliding-window"]
ac_rate: 62.26478848409315
likes: 870
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/max-consecutive-ones-iii/"
leetcode_com_url: "https://leetcode.com/problems/max-consecutive-ones-iii/"
---

# 1004. 最大连续1的个数 III / Max Consecutive Ones III

## 中文题目

给定一个二进制数组 `nums` 和一个整数 `k`，假设最多可以翻转 `k` 个 `0` ，则返回执行操作后 *数组中连续 `1` 的最大个数* 。

**示例 1：**

```
输入：nums = [1,1,1,0,0,0,1,1,1,1,0], K = 2
输出：6
解释：[1,1,1,0,0,1,1,1,1,1,1]
粗体数字从 0 翻转到 1，最长的子数组长度为 6。
```

**示例 2：**

```
输入：nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], K = 3
输出：10
解释：[0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
粗体数字从 0 翻转到 1，最长的子数组长度为 10。
```

**提示：**

- `1 <= nums.length <= 105`
- `nums[i]` 不是 0 就是 1
- `0 <= k <= nums.length`

## English Statement

Given a binary array `nums` and an integer `k`, return *the maximum number of consecutive* `1`*'s in the array if you can flip at most* `k` `0`'s.

**Example 1:**

```
Input: nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2
Output: 6
Explanation: [1,1,1,0,0,1,1,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
```

**Example 2:**

```
Input: nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3
Output: 10
Explanation: [0,0,1,1,1,1,1,1,1,1,1,1,0,0,0,1,1,1,1]
Bolded numbers were flipped from 0 to 1. The longest subarray is underlined.
```

**Constraints:**

- `1 <= nums.length <= 105`
- `nums[i]` is either 0 or 1.
- `0 <= k <= nums.length`

## Hints

- One thing's for sure, we will only flip a zero if it extends an existing window of 1s. Otherwise, there's no point in doing it, right? Think Sliding Window!
- Since we know this problem can be solved using the sliding window construct, we might as well focus in that direction for hints. Basically, in a given window, we can never have > K zeros, right?
- We don't have a fixed size window in this case. The window size can grow and shrink depending upon the number of zeros we have (we don't actually have to flip the zeros here!).
- The way to shrink or expand a window would be based on the number of zeros that can still be flipped and so on.

## Similar Questions

- [至多包含 K 个不同字符的最长子串](https://leetcode.cn/problems/longest-substring-with-at-most-k-distinct-characters/) (Medium)
- [替换后的最长重复字符](https://leetcode.cn/problems/longest-repeating-character-replacement/) (Medium)
- [最大连续 1 的个数](https://leetcode.cn/problems/max-consecutive-ones/) (Easy)
- [最大连续1的个数 II](https://leetcode.cn/problems/max-consecutive-ones-ii/) (Medium)
- [删掉一个元素以后全为 1 的最长子数组](https://leetcode.cn/problems/longest-subarray-of-1s-after-deleting-one-element/) (Medium)
- [考试的最大困扰度](https://leetcode.cn/problems/maximize-the-confusion-of-an-exam/) (Medium)
- [得到 K 个黑块的最少涂色次数](https://leetcode.cn/problems/minimum-recolors-to-get-k-consecutive-black-blocks/) (Easy)
- [最长优雅子数组](https://leetcode.cn/problems/longest-nice-subarray/) (Medium)
- [长度为 K 子数组中的最大和](https://leetcode.cn/problems/maximum-sum-of-distinct-subarrays-with-length-k/) (Medium)
- [最多可以摧毁的敌人城堡数目](https://leetcode.cn/problems/maximum-enemy-forts-that-can-be-captured/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int longestOnes(vector<int>& nums, int k) {
        
    }
};
```
