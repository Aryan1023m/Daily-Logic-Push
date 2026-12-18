#student id, corresponding score of N students
#also given: X->score to check, K->required frequency
#count how many times the score X appears.
#if the frequency of X  is greater than or equal to K, 
#print the last student id having score  X
#OTHERWISE print -1

def lastStudentID(student,x,k):
    count=0
    last_id=-1
    for student_id, score in student:
        if score==x:
            count+=1
            last_id=student_id
    if count>=k:
        return last_id
    else:
        return -1

t=int(input())
for _ in range(t):
    n=int(input())
    student=[]
    for _ in range(n):
        student_id, score=map(int, input().split())
        student.append((student_id, score))
    x=int(input())
    k=int(input())

    print(lastStudentID(student,x,k))


# 5
# 112 13
# 114 15
# 117 15
# 118 13
# 119 20
# 15
# 2