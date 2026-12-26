class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        switch_condition = dict()

        for i in range(len(bulbs)):
            if bulbs[i] in switch_condition:
                if switch_condition[bulbs[i]] == 1:
                    switch_condition[bulbs[i]] = 0
                else:
                    switch_condition[bulbs[i]] = 1
            else:
                switch_condition[bulbs[i]] = 1
        sorted_answer = [key for key, value in switch_condition.items() if value == 1]
        sorted_answer.sort()
        return sorted_answer
