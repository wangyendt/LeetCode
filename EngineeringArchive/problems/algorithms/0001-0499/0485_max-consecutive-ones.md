---
id: "485"
slug: "max-consecutive-ones"
difficulty: "Easy"
category: "Algorithms"
tags: ["array"]
ac_rate: 62.103950936322775
likes: 506
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/max-consecutive-ones/"
leetcode_com_url: "https://leetcode.com/problems/max-consecutive-ones/"
---

# 485. 最大连续 1 的个数 / Max Consecutive Ones

## 中文题目

给定一个二进制数组 `nums` ， 计算其中最大连续 `1` 的个数。

**示例 1：**

```
输入：nums = [1,1,0,1,1,1]
输出：3
解释：开头的两位和最后的三位都是连续 1 ，所以最大连续 1 的个数是 3.
```

**示例 2:**

```
输入：nums = [1,0,1,1,0,1]
输出：2
```

**提示：**

- `1 <= nums.length <= 105`
- `nums[i]` 不是 `0` 就是 `1`.

## English Statement

Given a binary array `nums`, return *the maximum number of consecutive* `1`*'s in the array*.

**Example 1:**

```
Input: nums = [1,1,0,1,1,1]
Output: 3
Explanation: The first two digits or the last three digits are consecutive 1s. The maximum number of consecutive 1s is 3.
```

**Example 2:**

```
Input: nums = [1,0,1,1,0,1]
Output: 2
```

**Constraints:**

- `1 <= nums.length <= 105`
- `nums[i]` is either `0` or `1`.

## Hints

- You need to think about two things as far as any window is concerned. One is the starting point for the window. How do you detect that a new window of 1s has started? The next part is detecting the ending point for this window. How do you detect the ending point for an existing window? If you figure these two things out, you will be able to detect the windows of consecutive ones. All that remains afterward is to find the longest such window and return the size.

## Similar Questions

- [最大连续1的个数 II](https://leetcode.cn/problems/max-consecutive-ones-ii/) (Medium)
- [最大连续1的个数 III](https://leetcode.cn/problems/max-consecutive-ones-iii/) (Medium)
- [连续字符](https://leetcode.cn/problems/consecutive-characters/) (Easy)
- [哪种连续子字符串更长](https://leetcode.cn/problems/longer-contiguous-segments-of-ones-than-zeros/) (Easy)
- [最长的字母序连续子字符串的长度](https://leetcode.cn/problems/length-of-the-longest-alphabetical-continuous-substring/) (Medium)
- [最多可以摧毁的敌人城堡数目](https://leetcode.cn/problems/maximum-enemy-forts-that-can-be-captured/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        
    }
};
```
