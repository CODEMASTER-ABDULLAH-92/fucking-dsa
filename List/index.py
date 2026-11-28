# =============================
# List
# =============================
# A list is a mutable, ordered collection of items that can hold elements of different data types.


# ==============================================
# Examples of lists
# ==============================================

empty_list = []
numbers = [1, 2, 3, 4, 5]
mixed = [1, "hello", 3.14, True, [1, 2]]  # Can mix types!
nested = [[1, 2], [3, 4], [5, 6]]         # List of lists



# Key Characteristics:

# ✅ Ordered - Items have a defined order (index starting at 0)
# ✅ Mutable - Can be changed after creation (add, remove, modify)
# ✅ Dynamic - Can grow or shrink in size
# ✅ Heterogeneous - Can store different data types
# ✅ Indexable - Access items by index (positive and negative)



# Method 1: Square brackets
list1 = [1, 2, 3]

# Method 2: list() constructor
list2 = list((1, 2, 3))  # From tuple
list3 = list("hello")    # ['h', 'e', 'l', 'l', 'o']

# Method 3: List comprehension
list4 = [x*2 for x in range(5)]  # [0, 2, 4, 6, 8]




# ==================================
# Accessing An Element 
# ==================================


def indexing():
    fruits = ['apple', 'banana', 'cherry', 'date', 'elderberry']

    # Positive indexing (0 to n-1)
    print(fruits[0])   # 'apple'
    print(fruits[2])   # 'cherry'
    print(fruits[4])   # 'elderberry'

    # Negative indexing (-1 to -n)
    print(fruits[-1])  # 'elderberry' (last)
    print(fruits[-2])  # 'date' (second last)
    print(fruits[-5])  # 'apple' (first)

    # Slicing [start:end:step]
    print(fruits[1:4])     # ['banana', 'cherry', 'date']
    print(fruits[:3])      # ['apple', 'banana', 'cherry']
    print(fruits[2:])      # ['cherry', 'date', 'elderberry']
    print(fruits[::2])     # ['apple', 'cherry', 'elderberry']
    print(fruits[::])      # ['apple', 'banana', 'cherry', 'date', 'elderberry'] This will give us the complete list 
    
    #This return the list in the reverse order
    print(fruits[::-1])    # ['elderberry', 'date', 'cherry', 'banana', 'apple']


# indexing()




def adding_element():
    fruits = ['apple', 'banana']

    # append() - Add single element at end
    fruits.append('cherry')
    print(fruits)  # ['apple', 'banana', 'cherry']

    # insert() - Add at specific position
    fruits.insert(1, 'blueberry')
    print(fruits)  # ['apple', 'blueberry', 'banana', 'cherry']

    # extend() - Add multiple elements
    fruits.extend(['date', 'elderberry'])
    print(fruits)  # ['apple', 'blueberry', 'banana', 'cherry', 'date', 'elderberry']

    # Concatenation (+)
    more_fruits = fruits + ['fig', 'grape']
    print(more_fruits)  # ['apple', 'blueberry', 'banana', 'cherry', 'date', 'elderberry', 'fig', 'grape']

# adding_element()



# =============================================
# Modifying Lists (Removing Elements)
# =============================================

def remove_elements():
    nums = [1, 2, 3, 4, 5, 6, 7, 8]
    # Remove the first qurrance of element 
    nums.remove(4)
    print(nums)

    # pop remove the last element from the list 
    nums.pop()
    print(nums)

    nums.pop(2) # it removes the 2nd index element 
    print(nums)

    # delete the element from the specific index or slice 
    del nums[1]
    print(nums)

    # clear the complete list 
    nums.clear()
    print(nums)

# remove_elements()




# =============================================
# Modifying Lists (Updating Elements)
# =============================================

def update_list():
    numbers = [1, 2, 3, 4, 5]

    # Update single element
    numbers[2] = 30
    print(numbers)  # [1, 2, 30, 4, 5]

    # Update slice
    numbers[1:3] = [20, 25]
    print(numbers)  # [1, 20, 25, 4, 5]

    # Replace entire list
    numbers[:] = [10, 20, 30]
    print(numbers)  # [10, 20, 30]


# update_list()


# =============================================
# Modifying Lists (Updating Elements)
# =============================================

def update_list():
    numbers = [1, 2, 3, 4, 5]

    # Update single element
    numbers[2] = 30
    print(numbers)  # [1, 2, 30, 4, 5]

    # Update slice
    numbers[1:3] = [20, 25]
    print(numbers)  # [1, 20, 25, 4, 5]

    # Replace entire list
    numbers[:] = [10, 20, 30]
    print(numbers)  # [10, 20, 30]


# update_list()

# =============================================
# Common List Methods
# =============================================


nums = [3, 1, 4, 1, 5, 9, 2, 6, 5]


# Create a sample list
nums = [3, 1, 4, 1, 5, 9, 2, 6, 5]

# count() - Count occurrences
print(nums.count(5))  # 2

# index() - Find first occurrence index
print(nums.index(5))  # 4

# sort() - Sort in-place (ascending)
nums.sort()
print(nums)  # [1, 1, 2, 3, 4, 5, 5, 6, 9]

# sort() descending
nums.sort(reverse=True)
print(nums)  # [9, 6, 5, 5, 4, 3, 2, 1, 1]

# sorted() - Return new sorted list (original unchanged)
original = [3, 1, 4, 1, 5]
sorted_list = sorted(original)
print(sorted_list)  # [1, 1, 3, 4, 5]
print(original)     # [3, 1, 4, 1, 5] - unchanged

# reverse() - Reverse in-place
nums = [1, 2, 3, 4]
nums.reverse()
print(nums)  # [4, 3, 2, 1]

# copy() - Shallow copy
new_list = nums.copy()
print(new_list)  # [4, 3, 2, 1]

# len() - Get length (built-in function)
print(len(nums))  # 4






# Membership Operators

# Python has two membership operators, in and not in, which test whether a specific value exists inside a sequence or collection. These operations evaluate to boolean values, returning either True or False.

# 1: in
# 1: not in 

def membership_op():
    fruits = ['apple', 'banana', 'cherry']

    # in - Check if element exists
    print('banana' in fruits)    # True
    print('grape' in fruits)     # False

    # not in - Check if element doesn't exist
    print('grape' not in fruits) # True

    # Iteration
    for fruit in fruits:
        print(fruit)


# membership_op()



# Comparison Operators

list1 = [1, 2, 3]
list2 = [1, 2, 3]
list3 = [1, 2, 4]

print(list1 == list2)  # True
print(list1 == list3)  # False
print(list1 < list3)   # True (compares element by element)



matrix = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
]

for row in matrix:
    for element in row:
        print(element, end=" ")
print()
# end=" " tells Python to add a space instead of a newline after each printed value.



# ==========================
# Shallow Copy
# ==========================

import copy
# In shallow copy the original list is not changed 
original = [1, 2, 3, 4]
shallow = copy.copy(original) # The function copy.copy() creates a new list object. Now the original and shallow are two different lists  
shallow[0] = 100
print("Original: ", original) # [1, 2, 3, 4]
print("Shallow: ", shallow) # [100, 2, 3, 4]




# ==================================
# Shallow Copy with Nested List 
# ==================================
# But in case of nested list the original list is changed. 
original_nested = [[1, 2], [3, 4]]
shallow_nested = copy.copy(original_nested)
shallow_nested[1][1] = 300
print("Original: ", original_nested) # [[1, 2], [3, 300]]
print('Shallow: ', shallow_nested) # [[1, 2], [3, 300]]




# =================
# Deep Copy 
# =================
# In Deep Copy the original values are not changed it remain same 
# - Deep copy: creates a new outer list and new inner lists, so nested mutable objects are independent.


deep_original = [[1, 2], [3, 4]]
deep_nested = copy.deepcopy(deep_original)
deep_nested[0][0] = 100
print('Deep Original: ', deep_original) #Output: [[1,2], [3,4]]
print('Deep Copy: ', deep_nested) # Output: [[100, 2], [3, 4]]



# deepcopy() creates completely new objects, including all nested objects.

# original  ---> [[1, 2], [3, 4]]

# deep copy ---> [[1, 2], [3, 4]]

# The inner lists are different objects in memory. Therefore, changing the deep copy does not affect the original.

# ==============================
# Unpacking of the List 
# ==============================



numbers = [1, 2, 3]
a, b , c =  numbers
print(a, b, c)

num2 = [1,2,3,4,5,6,7]
first, *middle, end = num2
print(first)
print(middle)
print(end)

a,b,c,d = [1,2,3,4]
a,b,c,d = d,c,b,a
print(a,b,c,d)



# ===================
# Coding Exercise
# ===================

def maximum_number() -> int:
    list1 = [92,4,32,87,42,21, 94]
    maximum_value = list1[0]
    
    for i in range(len(list1)):
        if maximum_value < list1[i]:
            maximum_value = list1[i]
    
    return maximum_value
            
# result = maximum_number()
# print("Maximum Number: ", result)


def SecondLargestNumber() -> int:
    list1 = [92,4,32,87,42,21]
    maximum_value = list1[0]
    SecondLargest = 0
    
    for i in range(len(list1)):
        if maximum_value < list1[i]:
            SecondLargest = maximum_value
            maximum_value = list1[i]
        elif list1[i] > SecondLargest and list1[i] < maximum_value:
            SecondLargest = list1[i]
            
    return SecondLargest

result = SecondLargestNumber()
print('Second Largest: ', result)
    

 
def reverse_list() -> list:
    list1 = [92,4,32,87,42,21]
    # r1 = list1.reverse
    # print(r1)
    
    # l2 = list1[::-1]
    # print(l2)
    
    start = 0
    end = len(list1) - 1
    
    while start <= end:
        list1[start], list1[end] = list1[end], list1[start]
        start = start + 1
        end = end - 1
    
    return list1

# reverse_list()
    
l2 = reverse_list()
for i in l2:
    print(i)
    



# Common Mistakes You Must Avoid
# 1. Forgetting that Python indexing starts at zero.
# 2. Accessing an index outside the list's range.
# 3. Confusing append() with extend().
# 4. Using remove() when you actually need pop().
# 5. Assuming inserting at the beginning takes O(1).
# 6. Assuming every append() requires resizing.
# 7. Forgetting that slicing creates a new list.
# 8. Modifying a list while iterating over it without considering the consequences.
# 9. Confusing a list reference with a copied list.
# 10. Ignoring space complexity.
