---
id: "1186"
slug: "maximum-subarray-sum-with-one-deletion"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","dynamic-programming"]
ac_rate: 53.08011254257367
likes: 403
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/maximum-subarray-sum-with-one-deletion/"
leetcode_com_url: "https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/"
---

# 1186. 删除一次得到子数组最大和 / Maximum Subarray Sum with One Deletion

## 中文题目

给你一个整数数组，返回它的某个 **非空** 子数组（连续元素）在执行一次可选的删除操作后，所能得到的最大元素总和。换句话说，你可以从原数组中选出一个子数组，并可以决定要不要从中删除一个元素（只能删一次哦），（删除后）子数组中至少应当有一个元素，然后该子数组（剩下）的元素总和是所有子数组之中最大的。

注意，删除一个元素后，子数组 **不能为空**。

**示例 1：**

```
输入：arr = [1,-2,0,3]
输出：4
解释：我们可以选出 [1, -2, 0, 3]，然后删掉 -2，这样得到 [1, 0, 3]，和最大。
```

**示例 2：**

```
输入：arr = [1,-2,-2,3]
输出：3
解释：我们直接选出 [3]，这就是最大和。
```

**示例 3：**

```
输入：arr = [-1,-1,-1,-1]
输出：-1
解释：最后得到的子数组不能为空，所以我们不能选择 [-1] 并从中删去 -1 来得到 0。
     我们应该直接选择 [-1]，或者选择 [-1, -1] 再从中删去一个 -1。
```

**提示：**

- `1 <= arr.length <= 105`
- `-104 <= arr[i] <= 104`

## English Statement

Given an array of integers, return the maximum sum for a **non-empty** subarray (contiguous elements) with at most one element deletion. In other words, you want to choose a subarray and optionally delete one element from it so that there is still at least one element left and the sum of the remaining elements is maximum possible.

Note that the subarray needs to be **non-empty** after deleting one element.

**Example 1:**

```
Input: arr = [1,-2,0,3]
Output: 4
Explanation: Because we can choose [1, -2, 0, 3] and drop -2, thus the subarray [1, 0, 3] becomes the maximum value.
```

**Example 2:**

```
Input: arr = [1,-2,-2,3]
Output: 3
Explanation: We just choose [3] and it's the maximum sum.
```

**Example 3:**

```
Input: arr = [-1,-1,-1,-1]
Output: -1
Explanation: The final subarray needs to be non-empty. You can't choose [-1] and delete -1 from it, then get an empty subarray to make the sum equals to 0.
```

**Constraints:**

- `1 <= arr.length <= 105`
- `-104 <= arr[i] <= 104`

## Hints

- How to solve this problem if no deletions are allowed ?
- Try deleting each element and find the maximum subarray sum to both sides of that element.
- To do that efficiently, use the idea of Kadane's algorithm.

## Similar Questions

- [删除所有值为某个元素后的最大子数组和](https://leetcode.cn/problems/maximize-subarray-sum-after-removing-all-occurrences-of-one-element/) (Hard)
- [删除后的最大子数组元素和](https://leetcode.cn/problems/maximum-unique-subarray-sum-after-deletion/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def maximumSum(self, arr: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int maximumSum(vector<int>& arr) {
        
    }
};
```
