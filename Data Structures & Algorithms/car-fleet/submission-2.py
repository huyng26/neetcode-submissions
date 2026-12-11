class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_sp = [(p, s) for p, s in zip(position, speed)]
        pos_sp.sort(reverse = True)
        stack = []
        for p, s in pos_sp:
            # how long would the car reach the target from starting pos
            stack.append((target - p) / s)
            # pop if position further reach the dest longer than the position closer to target
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                # print(stack)
                stack.pop()
        return len(stack)