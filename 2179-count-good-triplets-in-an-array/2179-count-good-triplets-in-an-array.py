class Solution:
    def goodTriplets(self, nums1, nums2):

        n = len(nums1)

        pos = [0] * n

        for i in range(n):
            pos[nums1[i]] = i

        arr = []

        for num in nums2:
            arr.append(pos[num])

        bit = [0] * (n + 1)

        def update(i):
            while i <= n:
                bit[i] += 1
                i += i & -i

        def query(i):
            total = 0

            while i > 0:
                total += bit[i]
                i -= i & -i

            return total

        ans = 0

        for i in range(n):

            left = query(arr[i])

            right = (n - 1 - arr[i]) - (i - left)

            ans += left * right

            update(arr[i] + 1)

        return ans