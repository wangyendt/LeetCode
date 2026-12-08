# D02 — 时间戳对齐、区间合并、扫描线与防抖切分

[Taxonomy index](README.md)

## Domain Engineering Rationale & Project Mapping

把异步事件转成有序端点或区间，再进行对齐、覆盖、切分与间隙合并。

- `Multi-Sensor Timestamp Alignment`
- `Offline Waveform Annotation Tool`
- `Label QA & Segmentation`
- `Dual-Device EMG Sync`
- `BLE Reconnect Gap Merge`

## Subpattern Summary

| Subpattern | Primary | Secondary | Solved | New & unsolved |
| --- | --- | --- | --- | --- |
| `interval_merge_intersect_and_cover` | 73 | 9 | 38 | 23 |
| `sweep_line_and_difference_array` | 11 | 4 | 5 | 7 |
| `k_way_merge_and_timestamp_sync` | 12 | 1 | 5 | 4 |
| `scheduling_cooldown_and_debounce` | 20 | 8 | 17 | 6 |

## Top 25 Post-2023 Unsolved Gems

40 in this domain (front-end numeric ID > 2750).

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 3414 | [不重叠区间的最大得分](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md) | Hard | `新题2023+` | 59.4% | 17 | Primary |
| 3975 | [筛选忙碌区间](../problems/algorithms/3500-3999/3975_filter-occupied-intervals.md) | Medium | `新题2023+` | 61.5% | 4 | Primary |
| 4068 | [考虑空闲时间的会议最大收益](../problems/algorithms/4000-4499/4068_maximize-meeting-earnings-with-idle-gaps.md) | Hard | `新题2023+` | 54.4% | 3 | Primary |
| 4056 | [统计相交区间对 I](../problems/algorithms/4000-4499/4056_number-of-intersecting-interval-pairs-i.md) | Easy | `新题2023+` | 69.0% | 2 | Primary |
| 4057 | [统计相交区间对 II](../problems/algorithms/4000-4499/4057_number-of-intersecting-interval-pairs-ii.md) | Medium | `新题2023+` | 52.4% | 2 | Primary |
| 4086 | [覆盖目标区间的最少区间](../problems/algorithms/4000-4499/4086_minimum-interval-selection-to-cover-target-intervals.md) | Hard | `新题2023+` | 46.7% | 4 | Primary |
| 3169 | [无需开会的工作日](../problems/algorithms/3000-3499/3169_count-days-without-meetings.md) | Medium | `新题2023+` | 49.8% | 34 | Primary |
| 3680 | [生成赛程](../problems/algorithms/3500-3999/3680_generate-schedule.md) | Medium | `新题2023+` | 46.2% | 8 | Primary |
| 3439 | [重新安排会议得到最多空余时间 I](../problems/algorithms/3000-3499/3439_reschedule-meetings-for-maximum-free-time-i.md) | Medium | `新题2023+` | 60.1% | 106 | Secondary |
| 3440 | [重新安排会议得到最多空余时间 II](../problems/algorithms/3000-3499/3440_reschedule-meetings-for-maximum-free-time-ii.md) | Medium | `新题2023+` | 60.9% | 30 | Primary |
| 3655 | [区间乘法查询后的异或 II](../problems/algorithms/3500-3999/3655_xor-after-range-multiplication-queries-ii.md) | Hard | `新题2023+` | 52.6% | 26 | Primary |
| 2895 | [最小处理时间](../problems/algorithms/2500-2999/2895_minimum-processing-time.md) | Medium | `新题2023+` | 77.3% | 18 | Secondary |
| 3653 | [区间乘法查询后的异或 I](../problems/algorithms/3500-3999/3653_xor-after-range-multiplication-queries-i.md) | Medium | `新题2023+` | 65.9% | 17 | Primary |
| 3932 | [统计区间内的完全 K 次幂数量](../problems/algorithms/3500-3999/3932_count-k-th-roots-in-a-range.md) | Medium | `新题2023+` | 30.0% | 7 | Primary |
| 3954 | [区间内的兼容数字之和 I](../problems/algorithms/3500-3999/3954_sum-of-compatible-numbers-in-range-i.md) | Easy | `新题2023+` | 63.1% | 4 | Secondary |
| 3683 | [完成一个任务的最早时间](../problems/algorithms/3500-3999/3683_earliest-time-to-finish-one-task.md) | Easy | `新题2023+` | 87.6% | 2 | Primary |
| 3869 | [统计区间内奇妙数的数目](../problems/algorithms/3500-3999/3869_count-fancy-numbers-in-a-range.md) | Hard | `新题2023+` | 45.8% | 2 | Primary |
| 4025 | [交通灯的最大等待时间](../problems/algorithms/4000-4499/4025_minimize-the-maximum-waiting-time-at-synchronized-traffic-lights.md) | Medium | `新题2023+` | 72.6% | 2 | Primary |
| 4038 | [计算单个区间中出现的整数数量](../problems/algorithms/4000-4499/4038_count-integers-appearing-in-a-single-block.md) | Easy | `新题2023+` | 54.5% | 2 | Primary |
| 4080 | [设计公交车座位预订系统](../problems/algorithms/4000-4499/4080_design-bus-seat-booking-system.md) | Medium | `新题2023+` | 52.3% | 1 | Primary |
| 3355 | [零数组变换 I](../problems/algorithms/3000-3499/3355_zero-array-transformation-i.md) | Medium | `新题2023+` | 57.6% | 68 | Primary |
| 3356 | [零数组变换 II](../problems/algorithms/3000-3499/3356_zero-array-transformation-ii.md) | Medium | `新题2023+` | 45.2% | 60 | Secondary |
| 3362 | [零数组变换 III](../problems/algorithms/3000-3499/3362_zero-array-transformation-iii.md) | Medium | `新题2023+` | 59.0% | 57 | Secondary |
| 2772 | [使数组中的所有元素都等于零](../problems/algorithms/2500-2999/2772_apply-operations-to-make-all-array-elements-equal-to-zero.md) | Medium | `新题2023+` | 38.9% | 54 | Primary |
| 4009 | [最小化最大可能等待时间](../problems/algorithms/4000-4499/4009_minimum-possible-maximum-waiting-time.md) | Hard | `新题2023+` | 45.1% | 0 | Primary |

## Canonical Classics

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 56 | [合并区间](../problems/algorithms/0001-0499/0056_merge-intervals.md) | Medium | `已刷` | 54.5% | 2907 | Primary |
| LCR 074 | [合并区间](../problems/cn_special/LCR/LCR_074_SsGoHC.md) | Medium | `未刷` | 56.0% | 73 | Primary |
| 57 | [插入区间](../problems/algorithms/0001-0499/0057_insert-interval.md) | Medium | `已刷` | 43.2% | 1068 | Primary |
| 986 | [区间列表的交集](../problems/algorithms/0500-0999/0986_interval-list-intersections.md) | Medium | `未刷` | 69.2% | 467 | Primary |
| 435 | [无重叠区间](../problems/algorithms/0001-0499/0435_non-overlapping-intervals.md) | Medium | `未刷` | 53.7% | 1304 | Primary |
| 621 | [任务调度器](../problems/algorithms/0500-0999/0621_task-scheduler.md) | Medium | `未刷` | 61.3% | 1380 | Primary |
| 2580 | [统计将重叠区间合并成组的方案数](../problems/algorithms/2500-2999/2580_count-ways-to-group-overlapping-ranges.md) | Medium | `未刷` | 46.8% | 61 | Primary |
| 23 | [合并 K 个升序链表](../problems/algorithms/0001-0499/0023_merge-k-sorted-lists.md) | Hard | `已刷` | 64.3% | 3321 | Primary |
| 3414 | [不重叠区间的最大得分](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md) | Hard | `新题2023+` | 59.4% | 17 | Primary |
| 632 | [最小区间](../problems/algorithms/0500-0999/0632_smallest-range-covering-elements-from-k-lists.md) | Hard | `未刷` | 64.5% | 567 | Primary |
| 2406 | [将区间分为最少组数](../problems/algorithms/2000-2499/2406_divide-intervals-into-minimum-number-of-groups.md) | Medium | `已刷` | 54.1% | 109 | Primary |
| 1288 | [删除被覆盖区间](../problems/algorithms/1000-1499/1288_remove-covered-intervals.md) | Medium | `已刷` | 58.2% | 143 | Primary |
| 352 | [将数据流变为多个不相交区间](../problems/algorithms/0001-0499/0352_data-stream-as-disjoint-intervals.md) | Hard | `已刷` | 66.5% | 210 | Primary |
| 729 | [我的日程安排表 I](../problems/algorithms/0500-0999/0729_my-calendar-i.md) | Medium | `未刷` | 59.6% | 348 | Primary |
| 715 | [Range 模块](../problems/algorithms/0500-0999/0715_range-module.md) | Hard | `未刷` | 55.0% | 305 | Primary |
| 731 | [我的日程安排表 II](../problems/algorithms/0500-0999/0731_my-calendar-ii.md) | Medium | `未刷` | 64.8% | 284 | Primary |
| 3975 | [筛选忙碌区间](../problems/algorithms/3500-3999/3975_filter-occupied-intervals.md) | Medium | `新题2023+` | 61.5% | 4 | Primary |
| 4068 | [考虑空闲时间的会议最大收益](../problems/algorithms/4000-4499/4068_maximize-meeting-earnings-with-idle-gaps.md) | Hard | `新题2023+` | 54.4% | 3 | Primary |
| 228 | [汇总区间](../problems/algorithms/0001-0499/0228_summary-ranges.md) | Easy | `未刷` | 54.8% | 500 | Primary |
| 2446 | [判断两个事件是否存在冲突](../problems/algorithms/2000-2499/2446_determine-if-two-events-have-conflict.md) | Easy | `已刷` | 63.8% | 69 | Primary |
| 4056 | [统计相交区间对 I](../problems/algorithms/4000-4499/4056_number-of-intersecting-interval-pairs-i.md) | Easy | `新题2023+` | 69.0% | 2 | Primary |
| 4057 | [统计相交区间对 II](../problems/algorithms/4000-4499/4057_number-of-intersecting-interval-pairs-ii.md) | Medium | `新题2023+` | 52.4% | 2 | Primary |
| 915 | [分割数组](../problems/algorithms/0500-0999/0915_partition-array-into-disjoint-intervals.md) | Medium | `未刷` | 50.5% | 270 | Primary |
| 1353 | [最多可以参加的会议数目](../problems/algorithms/1000-1499/1353_maximum-number-of-events-that-can-be-attended.md) | Medium | `已刷` | 35.3% | 362 | Primary |
| 1751 | [最多可以参加的会议数目 II](../problems/algorithms/1500-1999/1751_maximum-number-of-events-that-can-be-attended-ii.md) | Hard | `已刷` | 62.7% | 142 | Primary |

## Complete Problem Index

### interval_merge_intersect_and_cover

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 56 | [合并区间](../problems/algorithms/0001-0499/0056_merge-intervals.md) | Medium | `已刷` | 54.5% | 2907 | Primary |
| 57 | [插入区间](../problems/algorithms/0001-0499/0057_insert-interval.md) | Medium | `已刷` | 43.2% | 1068 | Primary |
| 228 | [汇总区间](../problems/algorithms/0001-0499/0228_summary-ranges.md) | Easy | `未刷` | 54.8% | 500 | Primary |
| 327 | [区间和的个数](../problems/algorithms/0001-0499/0327_count-of-range-sum.md) | Hard | `已刷` | 41.2% | 624 | Primary |
| 330 | [按要求补齐数组](../problems/algorithms/0001-0499/0330_patching-array.md) | Hard | `已刷` | 53.7% | 393 | Primary |
| 352 | [将数据流变为多个不相交区间](../problems/algorithms/0001-0499/0352_data-stream-as-disjoint-intervals.md) | Hard | `已刷` | 66.5% | 210 | Primary |
| 435 | [无重叠区间](../problems/algorithms/0001-0499/0435_non-overlapping-intervals.md) | Medium | `未刷` | 53.7% | 1304 | Primary |
| 436 | [寻找右区间](../problems/algorithms/0001-0499/0436_find-right-interval.md) | Medium | `未刷` | 58.3% | 297 | Primary |
| 452 | [用最少数量的箭引爆气球](../problems/algorithms/0001-0499/0452_minimum-number-of-arrows-to-burst-balloons.md) | Medium | `未刷` | 53.8% | 1198 | Secondary |
| 598 | [区间加法 II](../problems/algorithms/0500-0999/0598_range-addition-ii.md) | Easy | `未刷` | 61.4% | 242 | Primary |
| 632 | [最小区间](../problems/algorithms/0500-0999/0632_smallest-range-covering-elements-from-k-lists.md) | Hard | `未刷` | 64.5% | 567 | Primary |
| 689 | [三个无重叠子数组的最大和](../problems/algorithms/0500-0999/0689_maximum-sum-of-3-non-overlapping-subarrays.md) | Hard | `未刷` | 58.6% | 451 | Secondary |
| 715 | [Range 模块](../problems/algorithms/0500-0999/0715_range-module.md) | Hard | `未刷` | 55.0% | 305 | Primary |
| 729 | [我的日程安排表 I](../problems/algorithms/0500-0999/0729_my-calendar-i.md) | Medium | `未刷` | 59.6% | 348 | Primary |
| 731 | [我的日程安排表 II](../problems/algorithms/0500-0999/0731_my-calendar-ii.md) | Medium | `未刷` | 64.8% | 284 | Primary |
| 732 | [我的日程安排表 III](../problems/algorithms/0500-0999/0732_my-calendar-iii.md) | Hard | `未刷` | 72.9% | 265 | Primary |
| 763 | [划分字母区间](../problems/algorithms/0500-0999/0763_partition-labels.md) | Medium | `未刷` | 79.0% | 1459 | Primary |
| 795 | [区间子数组个数](../problems/algorithms/0500-0999/0795_number-of-subarrays-with-bounded-maximum.md) | Medium | `未刷` | 58.6% | 417 | Primary |
| 915 | [分割数组](../problems/algorithms/0500-0999/0915_partition-array-into-disjoint-intervals.md) | Medium | `未刷` | 50.5% | 270 | Primary |
| 986 | [区间列表的交集](../problems/algorithms/0500-0999/0986_interval-list-intersections.md) | Medium | `未刷` | 69.2% | 467 | Primary |
| 1124 | [表现良好的最长时间段](../problems/algorithms/1000-1499/1124_longest-well-performing-interval.md) | Medium | `已刷` | 42.4% | 599 | Primary |
| 1235 | [规划兼职工作](../problems/algorithms/1000-1499/1235_maximum-profit-in-job-scheduling.md) | Hard | `已刷` | 60.3% | 513 | Primary |
| 1288 | [删除被覆盖区间](../problems/algorithms/1000-1499/1288_remove-covered-intervals.md) | Medium | `已刷` | 58.2% | 143 | Primary |
| 1326 | [灌溉花园的最少水龙头数目](../problems/algorithms/1000-1499/1326_minimum-number-of-taps-to-open-to-water-a-garden.md) | Hard | `已刷` | 54.8% | 305 | Primary |
| 1348 | [推文计数](../problems/algorithms/1000-1499/1348_tweet-counts-per-frequency.md) | Medium | `已刷` | 39.6% | 39 | Primary |
| 1353 | [最多可以参加的会议数目](../problems/algorithms/1000-1499/1353_maximum-number-of-events-that-can-be-attended.md) | Medium | `已刷` | 35.3% | 362 | Primary |
| 1450 | [在既定时间做作业的学生人数](../problems/algorithms/1000-1499/1450_number-of-students-doing-homework-at-a-given-time.md) | Easy | `已刷` | 83.7% | 117 | Primary |
| 1508 | [子数组和排序后的区间和](../problems/algorithms/1500-1999/1508_range-sum-of-sorted-subarray-sums.md) | Medium | `已刷` | 59.5% | 96 | Primary |
| 1523 | [在区间范围内统计奇数数目](../problems/algorithms/1500-1999/1523_count-odd-numbers-in-an-interval-range.md) | Easy | `已刷` | 52.8% | 153 | Primary |
| 1621 | [大小为 K 的不重叠线段的数目](../problems/algorithms/1500-1999/1621_number-of-sets-of-k-non-overlapping-line-segments.md) | Medium | `已刷` | 62.3% | 86 | Primary |
| 1751 | [最多可以参加的会议数目 II](../problems/algorithms/1500-1999/1751_maximum-number-of-events-that-can-be-attended-ii.md) | Hard | `已刷` | 62.7% | 142 | Primary |
| 1787 | [使所有区间的异或结果为零](../problems/algorithms/1500-1999/1787_make-the-xor-of-all-segments-equal-to-zero.md) | Hard | `已刷` | 63.6% | 147 | Primary |
| 1851 | [包含每个查询的最小区间](../problems/algorithms/1500-1999/1851_minimum-interval-to-include-each-query.md) | Hard | `已刷` | 53.4% | 178 | Primary |
| 1881 | [插入后的最大值](../problems/algorithms/1500-1999/1881_maximum-value-after-insertion.md) | Medium | `已刷` | 40.2% | 30 | Primary |
| 1883 | [准时抵达会议现场的最小跳过休息次数](../problems/algorithms/1500-1999/1883_minimum-skips-to-arrive-at-meeting-on-time.md) | Hard | `已刷` | 57.3% | 86 | Primary |
| 1893 | [检查是否区域内所有整数都被覆盖](../problems/algorithms/1500-1999/1893_check-if-all-the-integers-in-a-range-are-covered.md) | Easy | `已刷` | 59.6% | 167 | Primary |
| 1943 | [描述绘画结果](../problems/algorithms/1500-1999/1943_describe-the-painting.md) | Medium | `已刷` | 50.6% | 48 | Primary |
| 2008 | [出租车的最大盈利](../problems/algorithms/2000-2499/2008_maximum-earnings-from-taxi.md) | Medium | `已刷` | 56.7% | 187 | Primary |
| 2054 | [两个最好的不重叠活动](../problems/algorithms/2000-2499/2054_two-best-non-overlapping-events.md) | Medium | `已刷` | 52.6% | 98 | Primary |
| 2080 | [区间内查询数字的频率](../problems/algorithms/2000-2499/2080_range-frequency-queries.md) | Medium | `已刷` | 45.2% | 152 | Primary |
| 2117 | [一个区间内所有数乘积的缩写](../problems/algorithms/2000-2499/2117_abbreviating-the-product-of-a-range.md) | Hard | `已刷` | 30.0% | 12 | Primary |
| 2121 | [相同元素的间隔之和](../problems/algorithms/2000-2499/2121_intervals-between-identical-elements.md) | Medium | `已刷` | 41.4% | 63 | Primary |
| 2127 | [参加会议的最多员工数](../problems/algorithms/2000-2499/2127_maximum-employees-to-be-invited-to-a-meeting.md) | Hard | `已刷` | 54.2% | 259 | Secondary |
| 2276 | [统计区间中的整数数目](../problems/algorithms/2000-2499/2276_count-integers-in-intervals.md) | Hard | `已刷` | 49.7% | 113 | Primary |
| 2332 | [坐上公交的最晚时间](../problems/algorithms/2000-2499/2332_the-latest-time-to-catch-a-bus.md) | Medium | `已刷` | 31.6% | 99 | Primary |
| 2402 | [会议室 III](../problems/algorithms/2000-2499/2402_meeting-rooms-iii.md) | Hard | `已刷` | 41.9% | 83 | Primary |
| 2406 | [将区间分为最少组数](../problems/algorithms/2000-2499/2406_divide-intervals-into-minimum-number-of-groups.md) | Medium | `已刷` | 54.1% | 109 | Primary |
| 2409 | [统计共同度过的日子数](../problems/algorithms/2000-2499/2409_count-days-spent-together.md) | Easy | `已刷` | 58.2% | 101 | Primary |
| 2410 | [运动员和训练师的最大匹配数](../problems/algorithms/2000-2499/2410_maximum-matching-of-players-with-trainers.md) | Medium | `已刷` | 73.8% | 47 | Secondary |
| 2446 | [判断两个事件是否存在冲突](../problems/algorithms/2000-2499/2446_determine-if-two-events-have-conflict.md) | Easy | `已刷` | 63.8% | 69 | Primary |
| 2555 | [两个线段获得的最多奖品](../problems/algorithms/2500-2999/2555_maximize-win-from-two-segments.md) | Medium | `已刷` | 53.3% | 141 | Primary |
| 2563 | [统计公平数对的数目](../problems/algorithms/2500-2999/2563_count-the-number-of-fair-pairs.md) | Medium | `已刷` | 48.9% | 193 | Secondary |
| 2580 | [统计将重叠区间合并成组的方案数](../problems/algorithms/2500-2999/2580_count-ways-to-group-overlapping-ranges.md) | Medium | `未刷` | 46.8% | 61 | Primary |
| 2651 | [计算列车到站时间](../problems/algorithms/2500-2999/2651_calculate-delayed-arrival-time.md) | Easy | `已刷` | 84.4% | 88 | Primary |
| 2780 | [合法分割的最小下标](../problems/algorithms/2500-2999/2780_minimum-index-of-a-valid-split.md) | Medium | `新题2023+` | 67.0% | 18 | Secondary |
| 3169 | [无需开会的工作日](../problems/algorithms/3000-3499/3169_count-days-without-meetings.md) | Medium | `新题2023+` | 49.8% | 34 | Primary |
| 3413 | [收集连续 K 个袋子可以获得的最多硬币数量](../problems/algorithms/3000-3499/3413_maximum-coins-from-k-consecutive-bags.md) | Medium | `新题2023+` | 28.8% | 20 | Primary |
| 3414 | [不重叠区间的最大得分](../problems/algorithms/3000-3499/3414_maximum-score-of-non-overlapping-intervals.md) | Hard | `新题2023+` | 59.4% | 17 | Primary |
| 3439 | [重新安排会议得到最多空余时间 I](../problems/algorithms/3000-3499/3439_reschedule-meetings-for-maximum-free-time-i.md) | Medium | `新题2023+` | 60.1% | 106 | Secondary |
| 3440 | [重新安排会议得到最多空余时间 II](../problems/algorithms/3000-3499/3440_reschedule-meetings-for-maximum-free-time-ii.md) | Medium | `新题2023+` | 60.9% | 30 | Primary |
| 3508 | [设计路由器](../problems/algorithms/3500-3999/3508_implement-router.md) | Medium | `新题2023+` | 39.0% | 40 | Primary |
| 3653 | [区间乘法查询后的异或 I](../problems/algorithms/3500-3999/3653_xor-after-range-multiplication-queries-i.md) | Medium | `新题2023+` | 65.9% | 17 | Primary |
| 3655 | [区间乘法查询后的异或 II](../problems/algorithms/3500-3999/3655_xor-after-range-multiplication-queries-ii.md) | Hard | `新题2023+` | 52.6% | 26 | Primary |
| 3709 | [设计考试分数记录器](../problems/algorithms/3500-3999/3709_design-exam-scores-tracker.md) | Medium | `新题2023+` | 56.4% | 6 | Primary |
| 3869 | [统计区间内奇妙数的数目](../problems/algorithms/3500-3999/3869_count-fancy-numbers-in-a-range.md) | Hard | `新题2023+` | 45.8% | 2 | Primary |
| 3932 | [统计区间内的完全 K 次幂数量](../problems/algorithms/3500-3999/3932_count-k-th-roots-in-a-range.md) | Medium | `新题2023+` | 30.0% | 7 | Primary |
| 3951 | [维持亮度的最小总能量](../problems/algorithms/3500-3999/3951_minimum-energy-to-maintain-brightness.md) | Medium | `新题2023+` | 54.6% | 1 | Primary |
| 3954 | [区间内的兼容数字之和 I](../problems/algorithms/3500-3999/3954_sum-of-compatible-numbers-in-range-i.md) | Easy | `新题2023+` | 63.1% | 4 | Secondary |
| 3975 | [筛选忙碌区间](../problems/algorithms/3500-3999/3975_filter-occupied-intervals.md) | Medium | `新题2023+` | 61.5% | 4 | Primary |
| 3986 | [统计起止时间经过的秒数](../problems/algorithms/3500-3999/3986_number-of-elapsed-seconds-between-two-times.md) | Easy | `新题2023+` | 83.8% | 3 | Primary |
| 4031 | [找到所有数组中消失的数字 II](../problems/algorithms/4000-4499/4031_find-all-numbers-disappeared-in-an-array-ii.md) | Medium | `新题2023+` | 55.0% | 1 | Primary |
| 4038 | [计算单个区间中出现的整数数量](../problems/algorithms/4000-4499/4038_count-integers-appearing-in-a-single-block.md) | Easy | `新题2023+` | 54.5% | 2 | Primary |
| 4045 | [统计机器人组数](../problems/algorithms/4000-4499/4045_count-robot-groups.md) | Medium | `新题2023+` | 43.4% | 2 | Secondary |
| 4056 | [统计相交区间对 I](../problems/algorithms/4000-4499/4056_number-of-intersecting-interval-pairs-i.md) | Easy | `新题2023+` | 69.0% | 2 | Primary |
| 4057 | [统计相交区间对 II](../problems/algorithms/4000-4499/4057_number-of-intersecting-interval-pairs-ii.md) | Medium | `新题2023+` | 52.4% | 2 | Primary |
| 4068 | [考虑空闲时间的会议最大收益](../problems/algorithms/4000-4499/4068_maximize-meeting-earnings-with-idle-gaps.md) | Hard | `新题2023+` | 54.4% | 3 | Primary |
| 4086 | [覆盖目标区间的最少区间](../problems/algorithms/4000-4499/4086_minimum-interval-selection-to-cover-target-intervals.md) | Hard | `新题2023+` | 46.7% | 4 | Primary |
| LCP 32 | [批量处理任务](../problems/cn_special/LCP/LCP_32_t3fKg1.md) | Hard | `未刷` | 40.7% | 55 | Primary |
| LCP 78 | [城墙防线](../problems/cn_special/LCP/LCP_78_Nsibyl.md) | Medium | `未刷` | 50.8% | 12 | Primary |
| LCR 058 | [我的日程安排表 I](../problems/cn_special/LCR/LCR_058_fi9suh.md) | Medium | `未刷` | 61.1% | 71 | Primary |
| LCR 074 | [合并区间](../problems/cn_special/LCR/LCR_074_SsGoHC.md) | Medium | `未刷` | 56.0% | 73 | Primary |
| 面试题 16.13 | [平分正方形](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_16_13_bisect-squares-lcci.md) | Medium | `未刷` | 45.2% | 22 | Primary |

### sweep_line_and_difference_array

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 218 | [天际线问题](../problems/algorithms/0001-0499/0218_the-skyline-problem.md) | Hard | `已刷` | 56.1% | 928 | Primary |
| 391 | [完美矩形](../problems/algorithms/0001-0499/0391_perfect-rectangle.md) | Hard | `未刷` | 46.3% | 284 | Primary |
| 807 | [保持城市天际线](../problems/algorithms/0500-0999/0807_max-increase-to-keep-city-skyline.md) | Medium | `未刷` | 88.6% | 324 | Primary |
| 850 | [矩形面积 II](../problems/algorithms/0500-0999/0850_rectangle-area-ii.md) | Hard | `未刷` | 63.2% | 299 | Primary |
| 1094 | [拼车](../problems/algorithms/1000-1499/1094_car-pooling.md) | Medium | `已刷` | 53.9% | 462 | Secondary |
| 1854 | [人口最多的年份](../problems/algorithms/1500-1999/1854_maximum-population-year.md) | Easy | `已刷` | 71.3% | 98 | Secondary |
| 2381 | [字母移位 II](../problems/algorithms/2000-2499/2381_shifting-letters-ii.md) | Medium | `已刷` | 45.5% | 48 | Primary |
| 2670 | [找出不同元素数目差数组](../problems/algorithms/2500-2999/2670_find-the-distinct-difference-array.md) | Easy | `已刷` | 83.0% | 54 | Primary |
| 2772 | [使数组中的所有元素都等于零](../problems/algorithms/2500-2999/2772_apply-operations-to-make-all-array-elements-equal-to-zero.md) | Medium | `新题2023+` | 38.9% | 54 | Primary |
| 3229 | [使数组等于目标数组所需的最少操作次数](../problems/algorithms/3000-3499/3229_minimum-operations-to-make-array-equal-to-target.md) | Hard | `新题2023+` | 36.1% | 22 | Primary |
| 3355 | [零数组变换 I](../problems/algorithms/3000-3499/3355_zero-array-transformation-i.md) | Medium | `新题2023+` | 57.6% | 68 | Primary |
| 3356 | [零数组变换 II](../problems/algorithms/3000-3499/3356_zero-array-transformation-ii.md) | Medium | `新题2023+` | 45.2% | 60 | Secondary |
| 3362 | [零数组变换 III](../problems/algorithms/3000-3499/3362_zero-array-transformation-iii.md) | Medium | `新题2023+` | 59.0% | 57 | Secondary |
| 3454 | [分割正方形 II](../problems/algorithms/3000-3499/3454_separate-squares-ii.md) | Hard | `新题2023+` | 61.2% | 24 | Primary |
| 3914 | [使数组非递减需要的最小累计值](../problems/algorithms/3500-3999/3914_minimum-operations-to-make-array-non-decreasing.md) | Medium | `新题2023+` | 66.7% | 4 | Primary |

### k_way_merge_and_timestamp_sync

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 21 | [合并两个有序链表](../problems/algorithms/0001-0499/0021_merge-two-sorted-lists.md) | Easy | `已刷` | 68.3% | 4155 | Primary |
| 23 | [合并 K 个升序链表](../problems/algorithms/0001-0499/0023_merge-k-sorted-lists.md) | Hard | `已刷` | 64.3% | 3321 | Primary |
| 88 | [合并两个有序数组](../problems/algorithms/0001-0499/0088_merge-sorted-array.md) | Easy | `已刷` | 55.1% | 3074 | Primary |
| 148 | [排序链表](../problems/algorithms/0001-0499/0148_sort-list.md) | Medium | `已刷` | 67.7% | 2879 | Secondary |
| 539 | [最小时间差](../problems/algorithms/0500-0999/0539_minimum-time-difference.md) | Medium | `未刷` | 65.5% | 274 | Primary |
| 2570 | [合并两个二维数组 - 求和法](../problems/algorithms/2500-2999/2570_merge-two-2d-arrays-by-summing-values.md) | Easy | `已刷` | 72.0% | 27 | Primary |
| 3433 | [统计用户被提及情况](../problems/algorithms/3000-3499/3433_count-mentions-per-user.md) | Medium | `新题2023+` | 51.6% | 23 | Primary |
| 3801 | [合并有序列表的最小成本](../problems/algorithms/3500-3999/3801_minimum-cost-to-merge-sorted-lists.md) | Hard | `新题2023+` | 58.7% | 7 | Primary |
| 4001 | [聚合两个时间序列](../problems/algorithms/4000-4499/4001_aggregate-two-time-series.md) | Medium | `新题2023+` | 70.4% | 3 | Primary |
| 4122 | [信号激活的最早时刻](../problems/algorithms/4000-4499/4122_earliest-signal-activation-times.md) | Medium | `新题2023+` | 50.9% | 1 | Primary |
| LCR 035 | [最小时间差](../problems/cn_special/LCR/LCR_035_569nqc.md) | Medium | `未刷` | 66.4% | 54 | Primary |
| LCR 078 | [合并 K 个升序链表](../problems/cn_special/LCR/LCR_078_vvXgSW.md) | Hard | `未刷` | 65.7% | 125 | Primary |
| 面试题 10.01 | [合并排序的数组](../problems/cn_special/interview/%E9%9D%A2%E8%AF%95%E9%A2%98_10_01_sorted-merge-lcci.md) | Easy | `未刷` | 56.2% | 191 | Primary |

### scheduling_cooldown_and_debounce

| ID | Title | Difficulty | Status | AC% | Likes | Domain role |
| --- | --- | --- | --- | --- | --- | --- |
| 309 | [买卖股票的最佳时机含冷冻期](../problems/algorithms/0001-0499/0309_best-time-to-buy-and-sell-stock-with-cooldown.md) | Medium | `未刷` | 65.6% | 1947 | Secondary |
| 621 | [任务调度器](../problems/algorithms/0500-0999/0621_task-scheduler.md) | Medium | `未刷` | 61.3% | 1380 | Primary |
| 630 | [课程表 III](../problems/algorithms/0500-0999/0630_course-schedule-iii.md) | Hard | `未刷` | 49.2% | 658 | Primary |
| 1029 | [两地调度](../problems/algorithms/1000-1499/1029_two-city-scheduling.md) | Medium | `已刷` | 71.3% | 353 | Primary |
| 1109 | [航班预订统计](../problems/algorithms/1000-1499/1109_corporate-flight-bookings.md) | Medium | `已刷` | 66.3% | 581 | Primary |
| 1267 | [统计参与通信的服务器](../problems/algorithms/1000-1499/1267_count-servers-that-communicate.md) | Medium | `已刷` | 71.5% | 146 | Secondary |
| 1335 | [工作计划的最低难度](../problems/algorithms/1000-1499/1335_minimum-difficulty-of-a-job-schedule.md) | Hard | `已刷` | 67.7% | 232 | Primary |
| 1606 | [找到处理最多请求的服务器](../problems/algorithms/1500-1999/1606_find-servers-that-handled-most-number-of-requests.md) | Hard | `已刷` | 51.0% | 195 | Primary |
| 1665 | [完成所有任务的最少初始能量](../problems/algorithms/1500-1999/1665_minimum-initial-energy-to-finish-tasks.md) | Hard | `已刷` | 72.1% | 115 | Primary |
| 1701 | [平均等待时间](../problems/algorithms/1500-1999/1701_average-waiting-time.md) | Medium | `已刷` | 62.4% | 27 | Primary |
| 1723 | [完成所有工作的最短时间](../problems/algorithms/1500-1999/1723_find-minimum-time-to-finish-all-jobs.md) | Hard | `已刷` | 51.6% | 357 | Secondary |
| 1834 | [单线程 CPU](../problems/algorithms/1500-1999/1834_single-threaded-cpu.md) | Medium | `已刷` | 40.7% | 144 | Secondary |
| 1845 | [座位预约管理系统](../problems/algorithms/1500-1999/1845_seat-reservation-manager.md) | Medium | `已刷` | 57.5% | 66 | Primary |
| 1882 | [使用服务器处理任务](../problems/algorithms/1500-1999/1882_process-tasks-using-servers.md) | Medium | `已刷` | 41.4% | 111 | Secondary |
| 1986 | [完成任务的最少工作时间段](../problems/algorithms/1500-1999/1986_minimum-number-of-work-sessions-to-finish-the-tasks.md) | Medium | `已刷` | 38.4% | 112 | Secondary |
| 2244 | [完成所有任务需要的最少轮数](../problems/algorithms/2000-2499/2244_minimum-rounds-to-complete-all-tasks.md) | Medium | `已刷` | 65.6% | 60 | Primary |
| 2286 | [以组为单位订音乐会的门票](../problems/algorithms/2000-2499/2286_booking-concert-tickets-in-groups.md) | Hard | `已刷` | 37.6% | 79 | Primary |
| 2365 | [任务调度器 II](../problems/algorithms/2000-2499/2365_task-scheduler-ii.md) | Medium | `已刷` | 50.2% | 26 | Primary |
| 2380 | [二进制字符串重新安排顺序需要的时间](../problems/algorithms/2000-2499/2380_time-needed-to-rearrange-a-binary-string.md) | Medium | `已刷` | 57.3% | 31 | Primary |
| 2589 | [完成所有任务的最少时间](../problems/algorithms/2500-2999/2589_minimum-time-to-complete-all-tasks.md) | Hard | `未刷` | 59.0% | 96 | Primary |
| 2747 | [统计没有收到请求的服务器数目](../problems/algorithms/2500-2999/2747_count-zero-request-servers.md) | Medium | `已刷` | 50.2% | 39 | Primary |
| 2895 | [最小处理时间](../problems/algorithms/2500-2999/2895_minimum-processing-time.md) | Medium | `新题2023+` | 77.3% | 18 | Secondary |
| 3680 | [生成赛程](../problems/algorithms/3500-3999/3680_generate-schedule.md) | Medium | `新题2023+` | 46.2% | 8 | Primary |
| 3683 | [完成一个任务的最早时间](../problems/algorithms/3500-3999/3683_earliest-time-to-finish-one-task.md) | Easy | `新题2023+` | 87.6% | 2 | Primary |
| 4009 | [最小化最大可能等待时间](../problems/algorithms/4000-4499/4009_minimum-possible-maximum-waiting-time.md) | Hard | `新题2023+` | 45.1% | 0 | Primary |
| 4025 | [交通灯的最大等待时间](../problems/algorithms/4000-4499/4025_minimize-the-maximum-waiting-time-at-synchronized-traffic-lights.md) | Medium | `新题2023+` | 72.6% | 2 | Primary |
| 4080 | [设计公交车座位预订系统](../problems/algorithms/4000-4499/4080_design-bus-seat-booking-system.md) | Medium | `新题2023+` | 52.3% | 1 | Primary |
| LCP 10 | [二叉树任务调度](../problems/cn_special/LCP/LCP_10_er-cha-shu-ren-wu-diao-du.md) | Hard | `未刷` | 63.3% | 85 | Secondary |
