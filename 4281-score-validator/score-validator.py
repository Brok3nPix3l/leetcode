class Solution:
    def scoreValidator(self, events: list[str]) -> list[int]:
        score = counter = 0
        
        for event in events:

            match event:
                case '0' | '1' | '2' | '3' | '4' | '5' | '6':
                    score += int(event)
                case 'W':
                    counter += 1
                    if counter >= 10:
                        break
                case 'WD' | 'NB':
                    score += 1
        
        return [score, counter]