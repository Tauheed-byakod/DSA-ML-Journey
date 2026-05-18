def moveZeroes(nums):
    # Slow pointer - position for next non-zero element
    slow = 0
    
    # Fast pointer - scans through array
    for fast in range(len(nums)):
        if nums[fast] != 0:
            # Found non-zero element
            
            # Swap with position at slow pointer
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
    
    # No return needed - modified in-place
    return nums

# Test
nums = [0, 1, 0, 3, 12]
moveZeroes(nums)
print(nums)  # [1, 3, 12, 0, 0]