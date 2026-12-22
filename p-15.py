"""
#dictionary-task-number-one:
drones = {"id1": 1,
        "battery1": 90,
        "status": "idle",
    
        "id2": 2,
        "battery2": 25,
        "status": "idle"}
for k,v in drones.items():
    h = drones['id1'] + drones['id2']
    b = drones['battery1'] + drones['battery2']

print(f"ready drones: {h}")
print(f"battery percentage: {b}")
"""
"""
#number-2:
s1 = {'altitude':550,'targets':['tehran','paris','berlin']}
s2 = {'altitude':700,'targets':['london','tokyo']}

print(len(s1['targets']))
print(len(s2['targets']))

h1 = len(s1['targets']) + len(s2['targets'])
print(f"combined number of targets: {h1}")

#calculating-the-average:

h2 = s1['altitude'] + s2['altitude'] / 2
print(f"The average height: {h2}")
"""
#number-3:
a1 = {}
print("Enter 'q' to quit")
while True:
    m1 = input("Enter name: ")
    if m1 == 'q':
        break
    m2 = input("Enter age: ")
    if m2 == 'q':
        break
    if m1 and m2:
        a1[m1] = m2
        print(f"info: {a1}")
        continue
    