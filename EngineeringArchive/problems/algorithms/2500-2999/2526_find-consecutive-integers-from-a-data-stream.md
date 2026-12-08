---
id: "2526"
slug: "find-consecutive-integers-from-a-data-stream"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","queue","hash-table","counting","data-stream"]
ac_rate: 56.088007333944496
likes: 8
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/find-consecutive-integers-from-a-data-stream/"
leetcode_com_url: "https://leetcode.com/problems/find-consecutive-integers-from-a-data-stream/"
---

# 2526. 找到数据流中的连续整数 / Find Consecutive Integers from a Data Stream

## 中文题目

给你一个整数数据流，请你实现一个数据结构，检查数据流中最后 `k` 个整数是否 **等于** 给定值 `value` 。

请你实现 **DataStream** 类：

- `DataStream(int value, int k)` 用两个整数 `value` 和 `k` 初始化一个空的整数数据流。
- `boolean consec(int num)` 将 `num` 添加到整数数据流。如果后 `k` 个整数都等于 `value` ，返回 `true` ，否则返回 `false` 。如果少于 `k` 个整数，条件不满足，所以也返回 `false` 。

**示例 1：**

```
输入：
["DataStream", "consec", "consec", "consec", "consec"]
[[4, 3], [4], [4], [4], [3]]
输出：
[null, false, false, true, false]

解释：
DataStream dataStream = new DataStream(4, 3); // value = 4, k = 3 
dataStream.consec(4); // 数据流中只有 1 个整数，所以返回 False 。
dataStream.consec(4); // 数据流中只有 2 个整数
                      // 由于 2 小于 k ，返回 False 。
dataStream.consec(4); // 数据流最后 3 个整数都等于 value， 所以返回 True 。
dataStream.consec(3); // 最后 k 个整数分别是 [4,4,3] 。
                      // 由于 3 不等于 value ，返回 False 。
```

**提示：**

- `1 <= value, num <= 109`
- `1 <= k <= 105`
- 至多调用 `consec` 次数为 `105` 次。

## English Statement

For a stream of integers, implement a data structure that checks if the last `k` integers parsed in the stream are **equal** to `value`.

Implement the **DataStream** class:

- `DataStream(int value, int k)` Initializes the object with an empty integer stream and the two integers `value` and `k`.
- `boolean consec(int num)` Adds `num` to the stream of integers. Returns `true` if the last `k` integers are equal to `value`, and `false` otherwise. If there are less than `k` integers, the condition does not hold true, so returns `false`.

**Example 1:**

```
Input
["DataStream", "consec", "consec", "consec", "consec"]
[[4, 3], [4], [4], [4], [3]]
Output
[null, false, false, true, false]

Explanation
DataStream dataStream = new DataStream(4, 3); //value = 4, k = 3 
dataStream.consec(4); // Only 1 integer is parsed, so returns False. 
dataStream.consec(4); // Only 2 integers are parsed.
                      // Since 2 is less than k, returns False. 
dataStream.consec(4); // The 3 integers parsed are all equal to value, so returns True. 
dataStream.consec(3); // The last k integers parsed in the stream are [4,4,3].
                      // Since 3 is not equal to value, it returns False.
```

**Constraints:**

- `1 <= value, num <= 109`
- `1 <= k <= 105`
- At most `105` calls will be made to `consec`.

## Hints

- Keep track of the last integer which is not equal to `value`.
- Use a queue-type data structure to store the last `k` integers.

## Similar Questions

- [全 0 子数组的数目](https://leetcode.cn/problems/number-of-zero-filled-subarrays/) (Medium)

## Python3 Starter Code

```python
class DataStream:

    def __init__(self, value: int, k: int):
        

    def consec(self, num: int) -> bool:
        


# Your DataStream object will be instantiated and called as such:
# obj = DataStream(value, k)
# param_1 = obj.consec(num)
```

## C++ Starter Code

```cpp
class DataStream {
public:
    DataStream(int value, int k) {
        
    }
    
    bool consec(int num) {
        
    }
};

/**
 * Your DataStream object will be instantiated and called as such:
 * DataStream* obj = new DataStream(value, k);
 * bool param_1 = obj->consec(num);
 */
```
