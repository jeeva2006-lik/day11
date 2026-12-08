students = ["Vijay", "Ram", "Sita", "John", "Arjun"] 
students.append("Jeeva")
print(students)

numbers = [10, 20, 30] 
numbers.extend([40, 50, 60]) 
print(numbers)

fruits = ["Apple", "Banana", "Orange", "Grapes"] 
fruits.insert(2, "Mango") 
print(fruits)

numbers = [10, 20, 30, 40, 50] 
numbers.remove(30) 
print(numbers) 

numbers = [10, 20, 30, 40, 50] 
numbers.pop() 
print(numbers) 

numbers = [10, 20, 30, 40, 50] 
numbers.pop(2) 
print(numbers) 

colors = ["Red", "Green", "Blue", "Yellow"] 
colors.clear() 
print(colors) 

numbers = [10, 20, 30, 40, 50] 
print(numbers.index(40)) 

numbers = [10, 20, 10, 30, 10, 40] 
print(numbers.count(10))

numbers = [50, 20, 40, 10, 30] 
numbers.sort() 
print(numbers) 

numbers = [10, 20, 30, 40, 50] 
numbers.reverse() 
print(numbers) 

numbers = [10, 20, 30, 40, 50]
numbers_copy = numbers.copy()
print(numbers_copy)


numbers = [10, 20, 30, 40, 50]
numbers.insert(0, 100)
numbers.insert(len(numbers) // 2, 200)
numbers.append(300)
print(numbers)

marks = [45, 90, 67, 34, 89, 56]
marks.sort()
print(marks)
marks.sort(reverse=True)
print(marks)

numbers = [10, 20, 30, 20, 40, 20, 50]
#count the occurrences of 20 in the list
count_20 = numbers.count(20)
print(count_20)
