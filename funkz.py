import heapq

def merge_k_arrays(lists):
    heap = []
    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(heap, (lst[0], i, 0))  # (value, list index, element index)

    result = []
    while heap:
        val, i, j = heapq.heappop(heap)
        result.append(val)
        if j + 1 < len(lists[i]):
            heapq.heappush(heap, (lists[i][j + 1], i, j + 1))
    return result


def merge_k_lists(lists):
    heap = []
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = tail = ListNode(0)
    while heap:
        val, i, node = heapq.heappop(heap)
        tail.next = node
        tail = tail.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    tail.next = None
    return dummy.next

def max_subarray(nums): #kadane
    cur = best = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best

def longest_subarray_with_sum_k(nums, k): #store difference btwn desired and value and sum of everything till now. allows removal of useless subarrays that occured first
    first = {0: -1}
    s = 0
    best = 0
    for i, x in enumerate(nums):
        s += x
        if s not in first:
            first[s] = i
        if s - k in first:
            best = max(best, i - first[s - k])
    return best

def max_profit_k(prices, k): #k is number of transactions
    n = len(prices)
    if k >= n // 2:
        return sum(max(0, prices[i+1]-prices[i]) for i in range(n-1))
    dp0 = [0] * (k+1)
    dp1 = [-10**18] * (k+1)
    for price in prices:
        for t in range(k-1, -1, -1):
            dp0[t] = max(dp0[t], dp1[t] + price)
            dp1[t+1] = max(dp1[t+1], dp0[t] - price)
    return max(dp0)


