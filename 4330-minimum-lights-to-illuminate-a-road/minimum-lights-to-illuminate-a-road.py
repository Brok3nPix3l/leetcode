class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        pre = [0] * (n + 1)
        
        for i, v in enumerate(lights):
            if v > 0:
                pre[max(0, i - v)] += 1
                pre[min(n - 1, i + v) + 1] -= 1
        
        cur_illumination = 0
        cur_invisible_window_len = 0
        bulbs_required = 0
        for v in pre[:-1]:
            cur_illumination += v
            if cur_illumination == 0:
                cur_invisible_window_len += 1
            else:
                bulbs_required += int(ceil(cur_invisible_window_len / 3))
                cur_invisible_window_len = 0
        
        bulbs_required += int(ceil(cur_invisible_window_len / 3))
        return bulbs_required