class Solution:
    def isHappy(self, n: int) -> bool:
        visited = set()

        while n != 1:
            if n in visited:
                return False

            visited.add(n)

            suma = 0

            while n > 0:
                cifra = n % 10
                suma += cifra ** 2
                n //= 10

            n = suma

        return True