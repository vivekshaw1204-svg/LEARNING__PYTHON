marks = [6,5,3,4]
marks.append(5) #for adding new values 
print("now the new value of marks is", marks)
 
marks.sort() # for arrange the marks in assending order 
print("The value of marks in assending order is : ", marks)

marks.sort(reverse = True) #for desending order
print("The value of marks in desending order is : ", marks)

marks.reverse() #mirror value  
print("The mirror image of list is : " , marks)

marks.insert(1,5) #insering the element into a index number
print("5 is insret where the index value is 1 : ", marks) 
marks.remove(5) #1st coming 5 will be delete
print(marks)

