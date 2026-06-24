class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        pair = [[p, s] for p, s in zip(position,speed)]
        
        pair.sort(reverse = True)

        stack = [] 
        for p, s in pair:
            # Correct formula: time = distance / speed
            time_to_target = (target - p) / s
            stack.append(time_to_target)
            
            # If the current car arrives faster than or at the same time as the car ahead of it,
            # they collide and form a single fleet. The faster car slows down.
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        
        return len(stack)