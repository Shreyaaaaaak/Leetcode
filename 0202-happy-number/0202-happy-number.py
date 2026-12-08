class Solution:
    def isHappy(self, n: int) -> bool:
        def get_next(num):
            total = 0
            while num > 0:
                digit = num % 10
                total += digit ** 2
                num //= 10
            return total
        slow = n 
        fast = n
        while True :
            slow = get_next(slow)
            fast = get_next(get_next(fast))
            if fast == 1:
                return True
            elif slow == fast:
                return False        
