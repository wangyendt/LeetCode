---
id: "1985"
slug: "find-the-kth-largest-integer-in-the-array"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","string","divide-and-conquer","quickselect","sorting","heap-priority-queue"]
ac_rate: 44.95952723841685
likes: 60
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-the-kth-largest-integer-in-the-array/"
leetcode_com_url: "https://leetcode.com/problems/find-the-kth-largest-integer-in-the-array/"
---

# 1985. 找出数组中的第 K 大整数 / Find the Kth Largest Integer in the Array

## 中文题目

给你一个字符串数组 `nums` 和一个整数 `k` 。`nums` 中的每个字符串都表示一个不含前导零的整数。

返回 `nums` 中表示第 `k` 大整数的字符串。

**注意：**重复的数字在统计时会视为不同元素考虑。例如，如果 `nums` 是 `["1","2","2"]`，那么 `"2"` 是最大的整数，`"2"` 是第二大的整数，`"1"` 是第三大的整数。

**示例 1：**

```
输入：nums = ["3","6","7","10"], k = 4
输出："3"
解释：
nums 中的数字按非递减顺序排列为 ["3","6","7","10"]
其中第 4 大整数是 "3"
```

**示例 2：**

```
输入：nums = ["2","21","12","1"], k = 3
输出："2"
解释：
nums 中的数字按非递减顺序排列为 ["1","2","12","21"]
其中第 3 大整数是 "2"
```

**示例 3：**

```
输入：nums = ["0","0"], k = 2
输出："0"
解释：
nums 中的数字按非递减顺序排列为 ["0","0"]
其中第 2 大整数是 "0"
```

**提示：**

- `1 <= k <= nums.length <= 104`
- `1 <= nums[i].length <= 100`
- `nums[i]` 仅由数字组成
- `nums[i]` 不含任何前导零

## English Statement

You are given an array of strings `nums` and an integer `k`. Each string in `nums` represents an integer without leading zeros.

Return *the string that represents the* `kth` ***largest integer** in* `nums`.

**Note**: Duplicate numbers should be counted distinctly. For example, if `nums` is `["1","2","2"]`, `"2"` is the first largest integer, `"2"` is the second-largest integer, and `"1"` is the third-largest integer.

**Example 1:**

```
Input: nums = ["3","6","7","10"], k = 4
Output: "3"
Explanation:
The numbers in nums sorted in non-decreasing order are ["3","6","7","10"].
The 4th largest integer in nums is "3".
```

**Example 2:**

```
Input: nums = ["2","21","12","1"], k = 3
Output: "2"
Explanation:
The numbers in nums sorted in non-decreasing order are ["1","2","12","21"].
The 3rd largest integer in nums is "2".
```

**Example 3:**

```
Input: nums = ["0","0"], k = 2
Output: "0"
Explanation:
The numbers in nums sorted in non-decreasing order are ["0","0"].
The 2nd largest integer in nums is "0".
```

**Constraints:**

- `1 <= k <= nums.length <= 104`
- `1 <= nums[i].length <= 100`
- `nums[i]` consists of only digits.
- `nums[i]` will not have any leading zeros.

## Hints

- If two numbers have different lengths, which one will be larger?
- The longer number is the larger number.
- If two numbers have the same length, which one will be larger?
- Compare the two numbers starting from the most significant digit. Once you have found the first digit that differs, the one with the larger digit is the larger number.

## Similar Questions

- [数组中的第K个最大元素](https://leetcode.cn/problems/kth-largest-element-in-an-array/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def kthLargestNumber(self, nums: List[str], k: int) -> str:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    string kthLargestNumber(vector<string>& nums, int k) {
        
    }
};
```
