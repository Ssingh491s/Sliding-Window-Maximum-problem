import random
def sliding_window_maximum(nums, k):
    if not nums or k <= 0 or k > len(nums):
        return []

    result = []  # To store the maximum talents for each window
    max_values = []  # To maintain the maximum talents within the current window

    for i in range(len(nums)):
        # Remove elements that are out of the current window
        while max_values and max_values[0][0] < i - k + 1:
            max_values.pop(0)  # O(1) - Amortized constant time per operation

        # Remove elements smaller than the current element from the back
        while max_values and nums[max_values[-1][0]] < nums[i]:
            max_values.pop()  # O(1) - Amortized constant time per operation

        # Add the current element to the list of potential maximum talents
        max_values.append((i, nums[i]))  # O(1) - Constant time per operation

        # Add the maximum talent to the result when the window is fully formed
        if i >= k - 1:
            result.append(max_values[0][1])  # O(1) - Constant time per operation

    if not result and k > 0:
        raise IndexError("The sliding window is empty.")  # O(1) - Constant time

    return result
# Testing the function with random input
# Generating a random list of talents
#random_list = [random.randint(1, 100) for _ in range(10)]
# Generating a random window size
#random_window_size = random.randint(1, len(random_list))
#print("Random List:", random_list)
#print("Random Window Size:", random_window_size)
#result = sliding_window_maximum(random_list, random_window_size)
#print("Result:", result)

try:
    # Read input from file
    with open('C:/Bits Pilani/2.DSECLZG519 Data Structures and Algorithms Design/Assignments/InputPS02.txt', 'r') as file:
        # Read the first line containing talents
        talents_line = file.readline().split(':')[-1].strip()
        talents = list(map(int, talents_line[1:-1].split(',')))  # Convert talents to integers

        # Read the second line containing window size
        window_size_line = file.readline().split(':')[-1].strip()
        window_size = int(window_size_line)

    # Validate input
    if window_size <= 0 or window_size > len(talents):
        raise ValueError("Invalid window size")

    # Calculate result using the sliding_window_maximum function
    result = sliding_window_maximum(talents, window_size)

    # Write result to file
    with open('C:/Bits Pilani/2.DSECLZG519 Data Structures and Algorithms Design/Assignments/outputPS02.txt', 'w') as file:
        # Write talents line
        file.write(f"Contestant Talents: {talents}\n")

        # Write window size line
        file.write(f"Window Size: {window_size}\n")

        # Write result line
        file.write(f"Result: {result}\n")

    print(result)

except FileNotFoundError as fnfe:
    print(f"Error: {fnfe}")
except ValueError as ve:
    print(f"Error: {ve}")
except IndexError:
    print("Error: The sliding window is empty.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

