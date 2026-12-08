---
id: "2349"
slug: "design-a-number-container-system"
difficulty: "Medium"
category: "Algorithms"
tags: ["design","hash-table","ordered-set","heap-priority-queue"]
ac_rate: 49.844606552423706
likes: 62
local_solved: true
leetcode_cn_url: "https://leetcode.cn/problems/design-a-number-container-system/"
leetcode_com_url: "https://leetcode.com/problems/design-a-number-container-system/"
---

# 2349. 设计数字容器系统 / Design a Number Container System

## 中文题目

设计一个数字容器系统，可以实现以下功能：

- 在系统中给定下标处 **插入** 或者 **替换** 一个数字。
- **返回** 系统中给定数字的最小下标。

请你实现一个 `NumberContainers` 类：

- `NumberContainers()` 初始化数字容器系统。
- `void change(int index, int number)` 在下标 `index` 处填入 `number` 。如果该下标 `index` 处已经有数字了，那么用 `number` 替换该数字。
- `int find(int number)` 返回给定数字 `number` 在系统中的最小下标。如果系统中没有 `number` ，那么返回 `-1` 。

**示例：**

```
输入：
["NumberContainers", "find", "change", "change", "change", "change", "find", "change", "find"]
[[], [10], [2, 10], [1, 10], [3, 10], [5, 10], [10], [1, 20], [10]]
输出：
[null, -1, null, null, null, null, 1, null, 2]

解释：
NumberContainers nc = new NumberContainers();
nc.find(10); // 没有数字 10 ，所以返回 -1 。
nc.change(2, 10); // 容器中下标为 2 处填入数字 10 。
nc.change(1, 10); // 容器中下标为 1 处填入数字 10 。
nc.change(3, 10); // 容器中下标为 3 处填入数字 10 。
nc.change(5, 10); // 容器中下标为 5 处填入数字 10 。
nc.find(10); // 数字 10 所在的下标为 1 ，2 ，3 和 5 。因为最小下标为 1 ，所以返回 1 。
nc.change(1, 20); // 容器中下标为 1 处填入数字 20 。注意，下标 1 处之前为 10 ，现在被替换为 20 。
nc.find(10); // 数字 10 所在下标为 2 ，3 和 5 。最小下标为 2 ，所以返回 2 。
```

**提示：**

- `1 <= index, number <= 109`
- 调用 `change` 和 `find` 的 **总次数** 不超过 `105` 次。

## English Statement

Design a number container system that can do the following:

- **Insert** or **Replace** a number at the given index in the system.
- **Return** the smallest index for the given number in the system.

Implement the `NumberContainers` class:

- `NumberContainers()` Initializes the number container system.
- `void change(int index, int number)` Fills the container at `index` with the `number`. If there is already a number at that `index`, replace it.
- `int find(int number)` Returns the smallest index for the given `number`, or `-1` if there is no index that is filled by `number` in the system.

**Example 1:**

```
Input
["NumberContainers", "find", "change", "change", "change", "change", "find", "change", "find"]
[[], [10], [2, 10], [1, 10], [3, 10], [5, 10], [10], [1, 20], [10]]
Output
[null, -1, null, null, null, null, 1, null, 2]

Explanation
NumberContainers nc = new NumberContainers();
nc.find(10); // There is no index that is filled with number 10. Therefore, we return -1.
nc.change(2, 10); // Your container at index 2 will be filled with number 10.
nc.change(1, 10); // Your container at index 1 will be filled with number 10.
nc.change(3, 10); // Your container at index 3 will be filled with number 10.
nc.change(5, 10); // Your container at index 5 will be filled with number 10.
nc.find(10); // Number 10 is at the indices 1, 2, 3, and 5. Since the smallest index that is filled with 10 is 1, we return 1.
nc.change(1, 20); // Your container at index 1 will be filled with number 20. Note that index 1 was filled with 10 and then replaced with 20. 
nc.find(10); // Number 10 is at the indices 2, 3, and 5. The smallest index that is filled with 10 is 2. Therefore, we return 2.
```

**Constraints:**

- `1 <= index, number <= 109`
- At most `105` calls will be made **in total** to `change` and `find`.

## Hints

- Use a hash table to efficiently map each number to all of its indices in the container and to map each index to their current number.
- In addition, you can use ordered set to store all of the indices for each number to solve the find method. Do not forget to update the ordered set according to the change method.

## Similar Questions

- [座位预约管理系统](https://leetcode.cn/problems/seat-reservation-manager/) (Medium)
- [设计食物评分系统](https://leetcode.cn/problems/design-a-food-rating-system/) (Medium)

## Python3 Starter Code

```python
class NumberContainers:

    def __init__(self):
        

    def change(self, index: int, number: int) -> None:
        

    def find(self, number: int) -> int:
        


# Your NumberContainers object will be instantiated and called as such:
# obj = NumberContainers()
# obj.change(index,number)
# param_2 = obj.find(number)
```

## C++ Starter Code

```cpp
class NumberContainers {
public:
    NumberContainers() {
        
    }
    
    void change(int index, int number) {
        
    }
    
    int find(int number) {
        
    }
};

/**
 * Your NumberContainers object will be instantiated and called as such:
 * NumberContainers* obj = new NumberContainers();
 * obj->change(index,number);
 * int param_2 = obj->find(number);
 */
```
