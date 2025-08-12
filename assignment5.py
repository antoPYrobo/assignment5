
students_marks = {"Alice":85, "Ben":75, "Carla":65}
s_n = input("Enter the students name: ")
result = (students_marks.get(s_n))
if(result != None):
  print(s_n+"'s marks: "+str(result)+"\n")
else:
  print("Student not found.\n")



o_l = [1,2,3,4,5,6,7,8,9,10]
print("Original list: "+str(o_l))
e_l = o_l[0:5]
print("Extracted first five elements: "+str(e_l))
r_l = list(reversed(e_l))
print("Reversed extracted elements: "+str(r_l))