def typical_person(salaries):
    # salaries: one number per person in the room, in thousands
    # return the salary of a typical person
    salaries.sort()
    l = len(salaries)
    return salaries[l//2] if l % 2 != 0 else (salaries[l//2] + salaries[l//2-1]) / 2.0 
