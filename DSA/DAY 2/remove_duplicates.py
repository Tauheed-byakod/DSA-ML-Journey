def removeDuplicates(nums):
    # Edge case: empty array
    if len(nums) == 0:
        return 0
    
    # Slow pointer - tracks position for next unique element
    slow = 0
    
    # Fast pointer - scans through array
    for fast in range(1, len(nums)):
        # Start from index 1 (comparing with previous)
        
        if nums[fast] != nums[slow]:
            # Found a new unique element!
            
            slow += 1  # Move slow pointer forward
            nums[slow] = nums[fast]  # Place unique element
    
    # Return count of unique elements
    return slow + 1  # +1 because index starts at 0

# Test
nums = [1, 1, 2, 2, 3]
length = removeDuplicates(nums)
print(length)  # Output: 3
print(nums[:length])  # Output: [1, 2, 3]