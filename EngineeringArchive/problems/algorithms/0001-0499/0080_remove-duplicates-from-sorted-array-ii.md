---
id: "80"
slug: "remove-duplicates-from-sorted-array-ii"
difficulty: "Medium"
category: "Algorithms"
tags: ["array","two-pointers"]
ac_rate: 63.38398955130473
likes: 1421
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/remove-duplicates-from-sorted-array-ii/"
leetcode_com_url: "https://leetcode.com/problems/remove-duplicates-from-sorted-array-ii/"
---

# 80. 删除有序数组中的重复项 II / Remove Duplicates from Sorted Array II

## 中文题目

给定一个按 **非递减顺序** 排列的整数数组 `nums`，请你 [**原地**](http://baike.baidu.com/item/%E5%8E%9F%E5%9C%B0%E7%AE%97%E6%B3%95) 删除部分重复元素，使得每个不同的元素 **最多出现两次**。元素的 **相对顺序** 应保持 **不变**。

由于在某些语言中无法改变数组的长度，因此必须将结果放在数组 `nums` 的**前半部分**。更准确地说，如果删除重复元素后有 `k` 个元素，那么 `nums` 的前 `k` 个元素应该保存最终结果。前 `k` 个元素之后的内容无关紧要。

将最终结果放入 `nums` 的前 `k` 个位置后，返回 `k`。

**不要** 为另一个数组分配额外空间。你必须使用 O(1) 的额外内存，**通过 [原地](http://baike.baidu.com/item/%E5%8E%9F%E5%9C%B0%E7%AE%97%E6%B3%95) 修改输入数组** 来完成此操作。

**自定义判题：**

判题程序将使用以下代码测试你的解答：

```
int[] nums = [...]; // 输入数组
int[] expectedNums = [...]; // 长度正确的预期答案

int k = removeDuplicates(nums); // 调用你的实现

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
```

如果所有断言都通过，那么你的解答将被 **接受**。

**示例 1：**

```
输入：nums = [1,1,1,2,2,3]
输出：5, nums = [1,1,2,2,3,_]
解释：你的函数应该返回 k = 5，并且 nums 的前五个元素分别为 1、1、2、2 和 3。
返回的 k 之后的元素是什么并不重要（因此用下划线表示）。
```

**示例 2：**

```
输入：nums = [0,0,1,1,1,1,2,3,3]
输出：7, nums = [0,0,1,1,2,3,3,_,_]
解释：你的函数应该返回 k = 7，并且 nums 的前七个元素分别为 0、0、1、1、2、3 和 3。
返回的 k 之后的元素是什么并不重要（因此用下划线表示）。
```

**提示：**

- `1 <= nums.length <= 3 * 104`
- `-104 <= nums[i] <= 104`
- `nums` 已按 **非递减** 顺序排列。

## English Statement

You are given an integer array `nums` sorted in **non-decreasing order**, remove some duplicates [**in-place**](https://en.wikipedia.org/wiki/In-place_algorithm) such that each unique element appears **at most twice**. The **relative order** of the elements should be kept the **same**.

Since it is impossible to change the length of the array in some languages, you must instead have the result be placed in the **first part** of the array `nums`. More formally, if there are `k` elements after removing the duplicates, then the first `k` elements of `nums` should hold the final result. It does not matter what you leave beyond the first `k` elements.

Return `k` after placing the final result in the first `k` slots of `nums`.

Do **not** allocate extra space for another array. You must do this by **modifying the input array [in-place](https://en.wikipedia.org/wiki/In-place_algorithm)** with O(1) extra memory.

**Custom Judge:**

The judge will test your solution with the following code:

```
int[] nums = [...]; // Input array
int[] expectedNums = [...]; // The expected answer with correct length

int k = removeDuplicates(nums); // Calls your implementation

assert k == expectedNums.length;
for (int i = 0; i < k; i++) {
    assert nums[i] == expectedNums[i];
}
```

If all assertions pass, then your solution will be **accepted**.

**Example 1:**

```
Input: nums = [1,1,1,2,2,3]
Output: 5, nums = [1,1,2,2,3,_]
Explanation: Your function should return k = 5, with the first five elements of nums being 1, 1, 2, 2 and 3 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Example 2:**

```
Input: nums = [0,0,1,1,1,1,2,3,3]
Output: 7, nums = [0,0,1,1,2,3,3,_,_]
Explanation: Your function should return k = 7, with the first seven elements of nums being 0, 0, 1, 1, 2, 3 and 3 respectively.
It does not matter what you leave beyond the returned k (hence they are underscores).
```

**Constraints:**

- `1 <= nums.length <= 3 * 104`
- `-104 <= nums[i] <= 104`
- `nums` is sorted in **non-decreasing** order.

## Hints

_No hints available._

## Similar Questions

- [删除有序数组中的重复项](https://leetcode.cn/problems/remove-duplicates-from-sorted-array/) (Easy)

## Python3 Starter Code

```python
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        
    }
};
```
