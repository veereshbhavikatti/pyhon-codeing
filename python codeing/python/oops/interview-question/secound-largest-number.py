nums=[2,85,54,44,25]
if len(nums)<2:
    print("no secound number")
else:
    firstLargest=nums[0]
    secondLargest=nums[0]

    for num in nums:
        if num > firstLargest:
            secondLargest=firstLargest
            firstLargest=num
        elif num > secondLargest and num != firstLargest:
            secondLargest=num
    if secondLargest == float('-inf'):
        print("no secound largest number")
    else:
        print("secound largest:", secondLargest)


# #######################################################################
# With using the bulid-in functions set()  max()

# num=[2,3,4,3,34,23,43]
# firstLargest=list(set(num)) #removes the dupicatics

# if len(firstLargest) < 2:
#     print("no secount numbers")
# else:
#     largest = max(firstLargest)
#     firstLargest.remove(largest)
#     secound_largest=max(firstLargest)
#     print("secound largest", secound_largest)



#######################################################