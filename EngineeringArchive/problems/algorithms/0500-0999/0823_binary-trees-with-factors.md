---
id: "823"
slug: "binary-trees-with-factors"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","dynamic-programming","sorting"]
ac_rate: 47.367286356324314
likes: 246
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/binary-trees-with-factors/"
leetcode_com_url: "https://leetcode.com/problems/binary-trees-with-factors/"
---

# 823. 带因子的二叉树 / Binary Trees With Factors

## 中文题目

给出一个含有不重复整数元素的数组 `arr` ，每个整数 `arr[i]` 均大于 1。

用这些整数来构建二叉树，每个整数可以使用任意次数。其中：每个非叶结点的值应等于它的两个子结点的值的乘积。

满足条件的二叉树一共有多少个？答案可能很大，返回 **对** `109 + 7` **取余** 的结果。

**示例 1:**

```
输入: arr = [2, 4]
输出: 3
解释: 可以得到这些二叉树: [2], [4], [4, 2, 2]
```

**示例 2:**

```
输入: arr = [2, 4, 5, 10]
输出: 7
解释: 可以得到这些二叉树: [2], [4], [5], [10], [4, 2, 2], [10, 2, 5], [10, 5, 2].
```

**提示：**

- `1 <= arr.length <= 1000`
- `2 <= arr[i] <= 109`
- `arr` 中的所有值 **互不相同**

## English Statement

Given an array of unique integers, `arr`, where each integer `arr[i]` is strictly greater than `1`.

We make a binary tree using these integers, and each number may be used for any number of times. Each non-leaf node's value should be equal to the product of the values of its children.

Return *the number of binary trees we can make*. The answer may be too large so return the answer **modulo** `109 + 7`.

**Example 1:**

```
Input: arr = [2,4]
Output: 3
Explanation: We can make these trees: [2], [4], [4, 2, 2]
```

**Example 2:**

```
Input: arr = [2,4,5,10]
Output: 7
Explanation: We can make these trees: [2], [4], [5], [10], [4, 2, 2], [10, 2, 5], [10, 5, 2].
```

**Constraints:**

- `1 <= arr.length <= 1000`
- `2 <= arr[i] <= 109`
- All the values of `arr` are **unique**.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def numFactoredBinaryTrees(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numFactoredBinaryTrees(vector<int>& arr) {
        
    }
};
```
