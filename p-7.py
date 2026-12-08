"""
def scientist(name,last_name,middle_name=''):
    #recalling_functions
    if middle_name:
        f_name = name + ' ' + middle_name + ' ' + last_name
    else:
        f_name = name + ' ' + last_name
    return f_name.title()

m1 = scientist('robert', 'oppenheimer')
print(f"Destroyer of worlds:{m1}")
m2 = scientist('robert', 'oppenheimer', middle_name='j')
print(f"Destroyer of worlds:{m2}")
"""
student = {'name':'ali','score':[18,20,22],'age':22}
def avg(a):
    #calculating-the-average-number
    for s in a['score']:
        t = 0
        if s == int(s):
            t += s
            a1 = t / len(student['score'])
            print(f"Average : {a1}")

avg(student)