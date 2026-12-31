class Solution:
    def secondsBetweenTimes(self, startTime: str, endTime: str) -> int:
        sh, sm, ss = map(int, startTime.split(':'))
        # print(f'sh={sh} sm={sm} ss={ss}')
        eh, em, es = map(int, endTime.split(':'))
        # print(f'eh={eh} em={em} es={es}')

        normalized_start = ss + sm * 60 + sh * 60 * 60
        # print(f'normalized_start={normalized_start}')
        normalized_end = es + em * 60 + eh * 60 * 60
        # print(f'normalized_end={normalized_end}')

        return normalized_end - normalized_start