---
id: "2023"
slug: "number-of-pairs-of-strings-with-concatenation-equal-to-target"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","hash-table","string","counting"]
ac_rate: 74.83375554148195
likes: 28
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/number-of-pairs-of-strings-with-concatenation-equal-to-target/"
leetcode_com_url: "https://leetcode.com/problems/number-of-pairs-of-strings-with-concatenation-equal-to-target/"
---

# 2023. 连接后等于目标字符串的字符串对 / Number of Pairs of Strings With Concatenation Equal to Target

## 中文题目

给你一个 **数字** 字符串数组 `nums` 和一个 **数字** 字符串 `target` ，请你返回 `nums[i] + nums[j]` （两个字符串连接）结果等于 `target` 的下标 `(i, j)` （需满足 `i != j`）的数目。

**示例 1：**

```
输入：nums = ["777","7","77","77"], target = "7777"
输出：4
解释：符合要求的下标对包括：
- (0, 1)："777" + "7"
- (1, 0)："7" + "777"
- (2, 3)："77" + "77"
- (3, 2)："77" + "77"
```

**示例 2：**

```
输入：nums = ["123","4","12","34"], target = "1234"
输出：2
解释：符合要求的下标对包括
- (0, 1)："123" + "4"
- (2, 3)："12" + "34"
```

**示例 3：**

```
输入：nums = ["1","1","1"], target = "11"
输出：6
解释：符合要求的下标对包括
- (0, 1)："1" + "1"
- (1, 0)："1" + "1"
- (0, 2)："1" + "1"
- (2, 0)："1" + "1"
- (1, 2)："1" + "1"
- (2, 1)："1" + "1"
```

**提示：**

- `2 <= nums.length <= 100`
- `1 <= nums[i].length <= 100`
- `2 <= target.length <= 100`
- `nums[i]` 和 `target` 只包含数字。
- `nums[i]` 和 `target` 不含有任何前导 0 。

## English Statement

Given an array of **digit** strings `nums` and a **digit** string `target`, return *the number of pairs of indices* `(i, j)` *(where* `i != j`*) such that the **concatenation** of* `nums[i] + nums[j]` *equals* `target`.

**Example 1:**

```
Input: nums = ["777","7","77","77"], target = "7777"
Output: 4
Explanation: Valid pairs are:
- (0, 1): "777" + "7"
- (1, 0): "7" + "777"
- (2, 3): "77" + "77"
- (3, 2): "77" + "77"
```

**Example 2:**

```
Input: nums = ["123","4","12","34"], target = "1234"
Output: 2
Explanation: Valid pairs are:
- (0, 1): "123" + "4"
- (2, 3): "12" + "34"
```

**Example 3:**

```
Input: nums = ["1","1","1"], target = "11"
Output: 6
Explanation: Valid pairs are:
- (0, 1): "1" + "1"
- (1, 0): "1" + "1"
- (0, 2): "1" + "1"
- (2, 0): "1" + "1"
- (1, 2): "1" + "1"
- (2, 1): "1" + "1"
```

**Constraints:**

- `2 <= nums.length <= 100`
- `1 <= nums[i].length <= 100`
- `2 <= target.length <= 100`
- `nums[i]` and `target` consist of digits.
- `nums[i]` and `target` do not have leading zeros.

## Hints

- Try to concatenate every two different strings from the list.
- Count the number of pairs with concatenation equals to target.

## Similar Questions

- [两数之和](https://leetcode.cn/problems/two-sum/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def numOfPairs(self, nums: List[str], target: str) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int numOfPairs(vector<string>& nums, string target) {
        
    }
};
```
