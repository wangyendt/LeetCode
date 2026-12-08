---
id: "952"
slug: "largest-component-size-by-common-factor"
difficulty: "Hard"
category: "Algorithms"
tags: ["union-find","array","hash-table","math","number-theory","prime-factorization"]
ac_rate: 52.34731178379266
likes: 225
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/largest-component-size-by-common-factor/"
leetcode_com_url: "https://leetcode.com/problems/largest-component-size-by-common-factor/"
---

# 952. 按公因数计算最大组件大小 / Largest Component Size by Common Factor

## 中文题目

给定一个由不同正整数的组成的非空数组 `nums` ，考虑下面的图：

- 有 `nums.length` 个节点，按从 `nums[0]` 到 `nums[nums.length - 1]` 标记；
- 只有当 `nums[i]` 和 `nums[j]` 共用一个大于 1 的公因数时，`nums[i]` 和 `nums[j]`之间才有一条边。

返回 *图中最大连通组件的大小* 。

**示例 1：**

![](https://assets.leetcode.com/uploads/2018/12/01/ex1.png)

```
输入：nums = [4,6,15,35]
输出：4
```

**示例 2：**

![](https://assets.leetcode.com/uploads/2018/12/01/ex2.png)

```
输入：nums = [20,50,9,63]
输出：2
```

**示例 3：**

![](https://assets.leetcode.com/uploads/2018/12/01/ex3.png)

```
输入：nums = [2,3,6,7,4,12,21,39]
输出：8
```

**提示：**

- `1 <= nums.length <= 2 * 104`
- `1 <= nums[i] <= 105`
- `nums` 中所有值都 **不同**

## English Statement

You are given an integer array of unique positive integers `nums`. Consider the following graph:

- There are `nums.length` nodes, labeled `nums[0]` to `nums[nums.length - 1]`,
- There is an undirected edge between `nums[i]` and `nums[j]` if `nums[i]` and `nums[j]` share a common factor greater than `1`.

Return *the size of the largest connected component in the graph*.

**Example 1:**

![](https://assets.leetcode.com/uploads/2018/12/01/ex1.png)

```
Input: nums = [4,6,15,35]
Output: 4
```

**Example 2:**

![](https://assets.leetcode.com/uploads/2018/12/01/ex2.png)

```
Input: nums = [20,50,9,63]
Output: 2
```

**Example 3:**

![](https://assets.leetcode.com/uploads/2018/12/01/ex3.png)

```
Input: nums = [2,3,6,7,4,12,21,39]
Output: 8
```

**Constraints:**

- `1 <= nums.length <= 2 * 104`
- `1 <= nums[i] <= 105`
- All the values of `nums` are **unique**.

## Hints

_No hints available._

## Similar Questions

- [字符串分组](https://leetcode.cn/problems/groups-of-strings/) (Hard)
- [数组乘积中的不同质因数数目](https://leetcode.cn/problems/distinct-prime-factors-of-product-of-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def largestComponentSize(self, nums: List[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int largestComponentSize(vector<int>& nums) {
        
    }
};
```
