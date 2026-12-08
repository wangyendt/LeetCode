---
id: "1982"
slug: "find-array-given-subset-sums"
difficulty: "Hard"
category: "Algorithms"
tags: ["array","hash-table","counting","sorting"]
ac_rate: 49.301274147143445
likes: 63
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-array-given-subset-sums/"
leetcode_com_url: "https://leetcode.com/problems/find-array-given-subset-sums/"
---

# 1982. 从子集的和还原数组 / Find Array Given Subset Sums

## 中文题目

存在一个未知数组需要你进行还原，给你一个整数 `n` 表示该数组的长度。另给你一个数组 `sums` ，由未知数组中全部 `2n` 个 **子集的和** 组成（子集中的元素没有特定的顺序）。

返回一个长度为 `n` 的数组 `ans` 表示还原得到的未知数组。如果存在 **多种** 答案，只需返回其中 **任意一个** 。

如果可以由数组 `arr` 删除部分元素（也可能不删除或全删除）得到数组 `sub` ，那么数组 `sub` 就是数组 `arr` 的一个 **子集** 。`sub` 的元素之和就是 `arr` 的一个 **子集的和** 。一个空数组的元素之和为 `0` 。

**注意：**生成的测试用例将保证至少存在一个正确答案。

**示例 1：**

```
输入：n = 3, sums = [-3,-2,-1,0,0,1,2,3]
输出：[1,2,-3]
解释：[1,2,-3] 能够满足给出的子集的和：
- []：和是 0
- [1]：和是 1
- [2]：和是 2
- [1,2]：和是 3
- [-3]：和是 -3
- [1,-3]：和是 -2
- [2,-3]：和是 -1
- [1,2,-3]：和是 0
注意，[1,2,-3] 的任何排列和 [-1,-2,3] 的任何排列都会被视作正确答案。
```

**示例 2：**

```
输入：n = 2, sums = [0,0,0,0]
输出：[0,0]
解释：唯一的正确答案是 [0,0] 。
```

**示例 3：**

```
输入：n = 4, sums = [0,0,5,5,4,-1,4,9,9,-1,4,3,4,8,3,8]
输出：[0,-1,4,5]
解释：[0,-1,4,5] 能够满足给出的子集的和。
```

**提示：**

- `1 <= n <= 15`
- `sums.length == 2n`
- `-104 <= sums[i] <= 104`

## English Statement

You are given an integer `n` representing the length of an unknown array that you are trying to recover. You are also given an array `sums` containing the values of all `2n` **subset sums** of the unknown array (in no particular order).

Return *the array* `ans` *of length* `n` *representing the unknown array. If **multiple** answers exist, return **any** of them*.

An array `sub` is a **subset** of an array `arr` if `sub` can be obtained from `arr` by deleting some (possibly zero or all) elements of `arr`. The sum of the elements in `sub` is one possible **subset sum** of `arr`. The sum of an empty array is considered to be `0`.

**Note:** Test cases are generated such that there will **always** be at least one correct answer.

**Example 1:**

```
Input: n = 3, sums = [-3,-2,-1,0,0,1,2,3]
Output: [1,2,-3]
Explanation: [1,2,-3] is able to achieve the given subset sums:
- []: sum is 0
- [1]: sum is 1
- [2]: sum is 2
- [1,2]: sum is 3
- [-3]: sum is -3
- [1,-3]: sum is -2
- [2,-3]: sum is -1
- [1,2,-3]: sum is 0
Note that any permutation of [1,2,-3] and also any permutation of [-1,-2,3] will also be accepted.
```

**Example 2:**

```
Input: n = 2, sums = [0,0,0,0]
Output: [0,0]
Explanation: The only correct answer is [0,0].
```

**Example 3:**

```
Input: n = 4, sums = [0,0,5,5,4,-1,4,9,9,-1,4,3,4,8,3,8]
Output: [0,-1,4,5]
Explanation: [0,-1,4,5] is able to achieve the given subset sums.
```

**Constraints:**

- `1 <= n <= 15`
- `sums.length == 2n`
- `-104 <= sums[i] <= 104`

## Hints

- What information do the two largest elements tell us?
- Can we use recursion to check all possible states?

## Similar Questions

- [子集](https://leetcode.cn/problems/subsets/) (Medium)
- [子集 II](https://leetcode.cn/problems/subsets-ii/) (Medium)
- [还原原数组](https://leetcode.cn/problems/recover-the-original-array/) (Hard)

## Python3 Starter Code

```python
class Solution:
    def recoverArray(self, n: int, sums: list[int]) -> list[int]:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<int> recoverArray(int n, vector<int>& sums) {
        
    }
};
```
