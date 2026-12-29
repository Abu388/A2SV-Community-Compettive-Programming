from typing import List

class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        
        if not digits:
            return []
        
        
        phone_map = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }
        
        
        def backtrack(index: int, path: List[str]):
            # Base case: If the current path's length is equal to digits length, add to result
            if index == len(digits):
                combinations.append("".join(path))
                return
            
            # Get the letters that the current digit maps to, and loop through them
            possible_letters = phone_map[digits[index]]
            for letter in possible_letters:
                # Append the letter to the path
                path.append(letter)
                # Move on to the next digit by incrementing the index
                backtrack(index + 1, path)
                # Backtrack by removing the last letter added
                path.pop()
        
        # Initialize the list to store the combinations
        combinations = []
        # Start the backtracking process from the first digit
        backtrack(0, [])
        # Return the complete list of combinations
        return combinations


