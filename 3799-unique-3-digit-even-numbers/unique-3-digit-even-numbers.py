class Solution(object):
    def totalNumbers(self, digits):
        """
        :type digits: List[int]
        :rtype: int
        """
        avail = [0] * 10
        for d in digits:
            avail[d] += 1

        count = 0
        for num in range(100, 1000, 2):
            need = [0] * 10
            need[num // 100] += 1
            need[(num // 10) % 10] += 1
            need[num % 10] += 1

            possible = True
            for d in range(10):
                if need[d] > avail[d]:
                    possible = False
                    break

            if possible:
                count += 1

        return count