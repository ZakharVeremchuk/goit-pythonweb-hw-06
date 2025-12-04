from my_select import select_1, select_2, select_3, select_4, select_5, select_6, select_7, select_8, select_9, select_10

print("Testing select_1: 5 students with highest average grade")
result = select_1()
print(result)
print()

print("Testing select_2: Student with highest average grade in a subject")
# Assuming subject id 1 exists
result = select_2(1)
print(result)
print()

print("Testing select_3: Average grade in groups for a subject")
# Assuming subject id 1 exists
result = select_3(1)
print(result)
print()

print("Testing select_4: Average grade on the stream")
result = select_4()
print(result)
print()

print("Testing select_5: Courses taught by a teacher")
# Assuming teacher id 1 exists
result = select_5(1)
print(result)
print()

print("Testing select_6: Students in a group")
# Assuming group id 1 exists
result = select_6(1)
print(result)
print()

print("Testing select_7: Grades of students in a group for a subject")
# Assuming group id 1 and subject id 1 exist
result = select_7(1, 1)
print(result)
print()

print("Testing select_8: Average grade given by a teacher")
# Assuming teacher id 1 exists
result = select_8(1)
print(result)
print()

print("Testing select_9: Courses attended by a student")
# Assuming student id 1 exists
result = select_9(1)
print(result)
print()

print("Testing select_10: Courses a student attends taught by a teacher")
# Assuming student id 1 and teacher id 1 exist
result = select_10(1, 1)
print(result)
print()

print("All tests completed.")
