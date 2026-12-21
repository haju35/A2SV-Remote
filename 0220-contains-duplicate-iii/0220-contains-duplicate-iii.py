
class Solution:
    def containsNearbyAlmostDuplicate(
        self, nums: list[int], indexDiff: int, valueDiff: int
    ) -> bool:

        if valueDiff < 0:
            return False

        buckets = {}
        width = valueDiff + 1

        for i, num in enumerate(nums):
            bucket_id = num // width

            # Same bucket means the difference is small enough
            if bucket_id in buckets:
                return True

            # Check the neighboring buckets
            if bucket_id - 1 in buckets:
                if abs(num - buckets[bucket_id - 1]) <= valueDiff:
                    return True

            if bucket_id + 1 in buckets:
                if abs(num - buckets[bucket_id + 1]) <= valueDiff:
                    return True

            # Add the current number
            buckets[bucket_id] = num

            # Keep only the previous indexDiff elements
            if i >= indexDiff:
                old_num = nums[i - indexDiff]
                old_bucket = old_num // width
                del buckets[old_bucket]

        return False
