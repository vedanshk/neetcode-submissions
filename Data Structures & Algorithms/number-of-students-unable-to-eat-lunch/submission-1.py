class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int: 
     
        rej = 0
        while students and  rej <= len(students):
            if students[0] == sandwiches[0]:
                students.pop(0)
                sandwiches.pop(0)
                rej = 0
                

            else:
                first  = students.pop(0)
                students.append(first)
                rej =  rej +1
                
        

        return len(students)
            

            
