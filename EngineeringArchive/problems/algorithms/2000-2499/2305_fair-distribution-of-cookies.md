---
id: "2305"
slug: "fair-distribution-of-cookies"
difficulty: "Medium"
category: "Algorithms"
tags: ["bit-manipulation","array","dynamic-programming","backtracking","bitmask"]
ac_rate: 74.34824830059013
likes: 121
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/fair-distribution-of-cookies/"
leetcode_com_url: "https://leetcode.com/problems/fair-distribution-of-cookies/"
---

# 2305. 公平分发饼干 / Fair Distribution of Cookies

## 中文题目

给你一个整数数组 `cookies` ，其中 `cookies[i]` 表示在第 `i` 个零食包中的饼干数量。另给你一个整数 `k` 表示等待分发零食包的孩子数量，**所有** 零食包都需要分发。在同一个零食包中的所有饼干都必须分发给同一个孩子，不能分开。

分发的 **不公平程度** 定义为单个孩子在分发过程中能够获得饼干的最大总数。

返回所有分发的最小不公平程度。

**示例 1：**

```
输入：cookies = [8,15,10,20,8], k = 2
输出：31
解释：一种最优方案是 [8,15,8] 和 [10,20] 。
- 第 1 个孩子分到 [8,15,8] ，总计 8 + 15 + 8 = 31 块饼干。
- 第 2 个孩子分到 [10,20] ，总计 10 + 20 = 30 块饼干。
分发的不公平程度为 max(31,30) = 31 。
可以证明不存在不公平程度小于 31 的分发方案。
```

**示例 2：**

```
输入：cookies = [6,1,3,2,2,4,1,2], k = 3
输出：7
解释：一种最优方案是 [6,1]、[3,2,2] 和 [4,1,2] 。
- 第 1 个孩子分到 [6,1] ，总计 6 + 1 = 7 块饼干。 
- 第 2 个孩子分到 [3,2,2] ，总计 3 + 2 + 2 = 7 块饼干。
- 第 3 个孩子分到 [4,1,2] ，总计 4 + 1 + 2 = 7 块饼干。
分发的不公平程度为 max(7,7,7) = 7 。
可以证明不存在不公平程度小于 7 的分发方案。
```

**提示：**

- `2 <= cookies.length <= 8`
- `1 <= cookies[i] <= 105`
- `2 <= k <= cookies.length`

## English Statement

You are given an integer array `cookies`, where `cookies[i]` denotes the number of cookies in the `ith` bag. You are also given an integer `k` that denotes the number of children to distribute **all** the bags of cookies to. All the cookies in the same bag must go to the same child and cannot be split up.

The **unfairness** of a distribution is defined as the **maximum** **total** cookies obtained by a single child in the distribution.

Return *the **minimum** unfairness of all distributions*.

**Example 1:**

```
Input: cookies = [8,15,10,20,8], k = 2
Output: 31
Explanation: One optimal distribution is [8,15,8] and [10,20]
- The 1st child receives [8,15,8] which has a total of 8 + 15 + 8 = 31 cookies.
- The 2nd child receives [10,20] which has a total of 10 + 20 = 30 cookies.
The unfairness of the distribution is max(31,30) = 31.
It can be shown that there is no distribution with an unfairness less than 31.
```

**Example 2:**

```
Input: cookies = [6,1,3,2,2,4,1,2], k = 3
Output: 7
Explanation: One optimal distribution is [6,1], [3,2,2], and [4,1,2]
- The 1st child receives [6,1] which has a total of 6 + 1 = 7 cookies.
- The 2nd child receives [3,2,2] which has a total of 3 + 2 + 2 = 7 cookies.
- The 3rd child receives [4,1,2] which has a total of 4 + 1 + 2 = 7 cookies.
The unfairness of the distribution is max(7,7,7) = 7.
It can be shown that there is no distribution with an unfairness less than 7.
```

**Constraints:**

- `2 <= cookies.length <= 8`
- `1 <= cookies[i] <= 105`
- `2 <= k <= cookies.length`

## Hints

- We have to give each bag to one of the children. How can we enumerate all of the possibilities?
- Use recursion and keep track of the current number of cookies each child has. Once all the bags have been distributed, find the child with the most cookies.

## Similar Questions

- [分割数组的最大值](https://leetcode.cn/problems/split-array-largest-sum/) (Hard)
- [将数组分割成和相等的子数组](https://leetcode.cn/problems/split-array-with-equal-sum/) (Hard)
- [划分为k个相等的子集](https://leetcode.cn/problems/partition-to-k-equal-sum-subsets/) (Medium)
- [两个数组最小的异或值之和](https://leetcode.cn/problems/minimum-xor-sum-of-two-arrays/) (Hard)
- [好子集的数目](https://leetcode.cn/problems/the-number-of-good-subsets/) (Hard)
- [完成任务的最少工作时间段](https://leetcode.cn/problems/minimum-number-of-work-sessions-to-finish-the-tasks/) (Medium)
- [将数组分成两个数组并最小化数组和的差](https://leetcode.cn/problems/partition-array-into-two-arrays-to-minimize-sum-difference/) (Hard)
- [被列覆盖的最多行数](https://leetcode.cn/problems/maximum-rows-covered-by-columns/) (Medium)
- [将钱分给最多的儿童](https://leetcode.cn/problems/distribute-money-to-maximum-children/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def distributeCookies(self, cookies: list[int], k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int distributeCookies(vector<int>& cookies, int k) {
        
    }
};
```
