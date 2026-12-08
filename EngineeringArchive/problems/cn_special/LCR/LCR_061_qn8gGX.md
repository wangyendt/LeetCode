---
id: "LCR 061"
slug: "qn8gGX"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","heap-priority-queue"]
ac_rate: 53.77675324417241
likes: 93
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/qn8gGX/"
leetcode_com_url: "https://leetcode.com/problems/qn8gGX/"
---

# LCR 061. 查找和最小的 K 对数字

## 中文题目

给定两个以升序排列的整数数组 `nums1` 和 `nums2` , 以及一个整数 `k` 。

定义一对值 `(u,v)`，其中第一个元素来自 `nums1`，第二个元素来自 `nums2` 。

请找到和最小的 `k` 个数对 `(u1,v1)`, ` (u2,v2)` ... `(uk,vk)` 。

**示例 1：**

```
输入: nums1 = [1,7,11], nums2 = [2,4,6], k = 3
输出: [1,2],[1,4],[1,6]
解释: 返回序列中的前 3 对数：
    [1,2],[1,4],[1,6],[7,2],[7,4],[11,2],[7,6],[11,4],[11,6]
```

**示例 2：**

```
输入: nums1 = [1,1,2], nums2 = [1,2,3], k = 2
输出: [1,1],[1,1]
解释: 返回序列中的前 2 对数：
     [1,1],[1,1],[1,2],[2,1],[1,2],[2,2],[1,3],[1,3],[2,3]
```

**示例 3：**

```
输入: nums1 = [1,2], nums2 = [3], k = 3 
输出: [1,3],[2,3]
解释: 也可能序列中所有的数对都被返回:[1,3],[2,3]
```

**提示：**

- `1 <= nums1.length, nums2.length <= 104`
- `-109 <= nums1[i], nums2[i] <= 109`
- `nums1`, `nums2` 均为升序排列
- `1 <= k <= 1000`

注意：本题与主站 373 题相同：[https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/](https://leetcode.cn/problems/find-k-pairs-with-smallest-sums/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def kSmallestPairs(self, nums1: List[int], nums2: List[int], k: int) -> List[List[int]]:
```

## C++ Starter Code

```cpp
class Solution {
public:
    vector<vector<int>> kSmallestPairs(vector<int>& nums1, vector<int>& nums2, int k) {

    }
};
```
