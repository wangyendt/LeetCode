---
id: "1850"
slug: "minimum-adjacent-swaps-to-reach-the-kth-smallest-number"
difficulty: "Medium"
category: "Algorithms"
tags: ["greedy","two-pointers","string"]
ac_rate: 65.48328582534336
likes: 72
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/minimum-adjacent-swaps-to-reach-the-kth-smallest-number/"
leetcode_com_url: "https://leetcode.com/problems/minimum-adjacent-swaps-to-reach-the-kth-smallest-number/"
---

# 1850. 邻位交换的最小次数 / Minimum Adjacent Swaps to Reach the Kth Smallest Number

## 中文题目

给你一个表示大整数的字符串 `num` ，和一个整数 `k` 。

如果某个整数是 `num` 中各位数字的一个 **排列** 且它的 **值大于** `num` ，则称这个整数为 **妙数** 。可能存在很多妙数，但是只需要关注 **值最小** 的那些。

- 例如，`num = "5489355142"` ：

  - 第 1 个最小妙数是 `"5489355214"`
  - 第 2 个最小妙数是 `"5489355241"`
  - 第 3 个最小妙数是 `"5489355412"`
  - 第 4 个最小妙数是 `"5489355421"`

返回要得到第 `k` 个 **最小妙数** 需要对 `num` 执行的 **相邻位数字交换的最小次数** 。

测试用例是按存在第 `k` 个最小妙数而生成的。

**示例 1：**

```
输入：num = "5489355142", k = 4
输出：2
解释：第 4 个最小妙数是 "5489355421" ，要想得到这个数字：
- 交换下标 7 和下标 8 对应的位："5489355142" -> "5489355412"
- 交换下标 8 和下标 9 对应的位："5489355412" -> "5489355421"
```

**示例 2：**

```
输入：num = "11112", k = 4
输出：4
解释：第 4 个最小妙数是 "21111" ，要想得到这个数字：
- 交换下标 3 和下标 4 对应的位："11112" -> "11121"
- 交换下标 2 和下标 3 对应的位："11121" -> "11211"
- 交换下标 1 和下标 2 对应的位："11211" -> "12111"
- 交换下标 0 和下标 1 对应的位："12111" -> "21111"
```

**示例 3：**

```
输入：num = "00123", k = 1
输出：1
解释：第 1 个最小妙数是 "00132" ，要想得到这个数字：
- 交换下标 3 和下标 4 对应的位："00123" -> "00132"
```

**提示：**

- `2 <= num.length <= 1000`
- `1 <= k <= 1000`
- `num` 仅由数字组成

## English Statement

You are given a string `num`, representing a large integer, and an integer `k`.

We call some integer **wonderful** if it is a **permutation** of the digits in `num` and is **greater in value** than `num`. There can be many wonderful integers. However, we only care about the **smallest-valued** ones.

- For example, when `num = "5489355142"`:

  - The 1<sup>st</sup> smallest wonderful integer is `"5489355214"`.
  - The 2<sup>nd</sup> smallest wonderful integer is `"5489355241"`.
  - The 3<sup>rd</sup> smallest wonderful integer is `"5489355412"`.
  - The 4<sup>th</sup> smallest wonderful integer is `"5489355421"`.

Return *the **minimum number of adjacent digit swaps** that needs to be applied to* `num` *to reach the* `kth` ***smallest wonderful** integer*.

The tests are generated in such a way that `kth` smallest wonderful integer exists.

**Example 1:**

```
Input: num = "5489355142", k = 4
Output: 2
Explanation: The 4th smallest wonderful number is "5489355421". To get this number:
- Swap index 7 with index 8: "5489355142" -> "5489355412"
- Swap index 8 with index 9: "5489355412" -> "5489355421"
```

**Example 2:**

```
Input: num = "11112", k = 4
Output: 4
Explanation: The 4th smallest wonderful number is "21111". To get this number:
- Swap index 3 with index 4: "11112" -> "11121"
- Swap index 2 with index 3: "11121" -> "11211"
- Swap index 1 with index 2: "11211" -> "12111"
- Swap index 0 with index 1: "12111" -> "21111"
```

**Example 3:**

```
Input: num = "00123", k = 1
Output: 1
Explanation: The 1st smallest wonderful number is "00132". To get this number:
- Swap index 3 with index 4: "00123" -> "00132"
```

**Constraints:**

- `2 <= num.length <= 1000`
- `1 <= k <= 1000`
- `num` only consists of digits.

## Hints

- Find the next permutation of the given string k times.
- Try to move each element to its correct position and calculate the number of steps.

## Similar Questions

- [下一个排列](https://leetcode.cn/problems/next-permutation/) (Medium)

## Python3 Starter Code

```python
class Solution:
    def getMinSwaps(self, num: str, k: int) -> int:
        
```

## C++ Starter Code

```cpp
class Solution {
public:
    int getMinSwaps(string num, int k) {
        
    }
};
```
