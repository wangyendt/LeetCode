---
id: "LCR 057"
slug: "7WqeDu"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","bucket-sort","ordered-set","sorting","sliding-window"]
ac_rate: 33.99393587510483
likes: 101
local_solved: false
leetcode_cn_url: "https://leetcode.cn/problems/7WqeDu/"
leetcode_com_url: "https://leetcode.com/problems/7WqeDu/"
---

# LCR 057. 存在重复元素 III

## 中文题目

给你一个整数数组 `nums` 和两个整数 `k` 和 `t` 。请你判断是否存在 **两个不同下标** `i` 和 `j`，使得 `abs(nums[i] - nums[j]) <= t` ，同时又满足 `abs(i - j) <= k` 。

如果存在则返回 `true`，不存在返回 `false`。

**示例 1：**

```
输入：nums = [1,2,3,1], k = 3, t = 0
输出：true
```

**示例 2：**

```
输入：nums = [1,0,1,1], k = 1, t = 2
输出：true
```

**示例 3：**

```
输入：nums = [1,5,9,1,5,9], k = 2, t = 3
输出：false
```

**提示：**

- `0 <= nums.length <= 2 * 104`
- `-231 <= nums[i] <= 231 - 1`
- `0 <= k <= 104`
- `0 <= t <= 231 - 1`

注意：本题与主站 220 题相同： [https://leetcode.cn/problems/contains-duplicate-iii/](https://leetcode.cn/problems/contains-duplicate-iii/)

## English Statement

English description is not available for the problem. Please switch to Chinese.

## Hints

_No hints available._

## Similar Questions

_No similar questions listed._

## Python3 Starter Code

```python
class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], k: int, t: int) -> bool:
```

## C++ Starter Code

```cpp
class Solution {
public:
    bool containsNearbyAlmostDuplicate(vector<int>& nums, int k, int t) {

    }
};
```
