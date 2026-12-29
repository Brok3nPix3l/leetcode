class Solution:
    def findValidElements(self, nums: list[int]) -> list[int]:
        n = len(nums)
        pre = max_pre(nums)
        suf = max_suf(nums)

        # print(f'pre {pre}')
        # print(f'suf {suf}')
        ans = []
        for i, num in enumerate(nums):
            if i == 0 or i == n - 1 or \
                i > 0 and num > pre[i - 1] or \
                i < n - 1 and num > suf[i + 1]:
                ans.append(num)
        
        return ans


def max_pre(nums: list[int]) -> list[int]:
    ans = [nums[0]] + [-1] * (len(nums) - 1)
    for i, num in enumerate(nums[1:]):
        idx = i + 1
        ans[idx] = max(ans[idx - 1], num)
    
    return ans


def max_suf(nums: list[int]) -> list[int]:
    n = len(nums)
    ans = [-1] * (n - 1) + [nums[-1]]
    for i, num in enumerate(nums[-2::-1]):
        idx = n - 2 - i
        ans[idx] = max(ans[idx + 1], num)
    
    return ans