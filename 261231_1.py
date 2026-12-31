def submit_assignment(on_time, late_min, has_comment, penalty):
    grade = 100
    
    if on_time == False:
        grade -= 10
        
    if late_min > 0:
        grade -= (late_min // 2)
    
    if has_comment == True:
        grade += 10
        
    grade -= penalty
    
    if grade >= 90:
        return 'A'
    elif grade >= 80:
        return 'B'
    elif grade >= 70:
        return 'C'
    elif grade >= 60:
        return 'D'
    else:
        return 'F'
    
print(submit_assignment(False,60,True,8))
