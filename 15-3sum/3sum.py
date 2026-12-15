class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans = set()

        for i in range(len(nums)-2):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            j = i+1
            k = len(nums)-1

            while k > j:
                total = nums[i] + nums[j] + nums[k]

                if total == 0:
                    ans.add((nums[i], nums[j], nums[k]))
                    k -= 1
                    j += 1

                elif total > 0:
                    k -= 1

                else:
                    j += 1

        return [list(t) for t in ans]