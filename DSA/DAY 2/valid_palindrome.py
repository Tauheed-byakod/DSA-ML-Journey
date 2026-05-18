def isPalindrome(s):
    # STEP 1: Clean the string
    # Remove non-alphanumeric and convert to lowercase
    cleaned = ""
    for char in s:
        if char.isalnum():  # isalnum() checks if alphanumeric
            cleaned += char.lower()
    
    # STEP 2: Two pointers approach
    left = 0
    right = len(cleaned) - 1
    
    # STEP 3: Compare from both ends moving inward
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False  # Mismatch found
        left += 1    # Move left pointer right
        right -= 1   # Move right pointer left
    
    # STEP 4: All characters matched
    return True

# Test
print(isPalindrome("A man, a plan, a canal: Panama"))  # True
print(isPalindrome("race a car"))  # False