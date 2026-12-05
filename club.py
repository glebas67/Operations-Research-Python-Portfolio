import pulp

model =pulp.LpProblem("hjjd", pulp.LpMinimize)

x1 = pulp.LpVariable("base", cat="Integer", lowBound=0)
x2 = pulp.LpVariable("max", cat="Integer", lowBound=0)
y= pulp.LpVariable("sis", cat="Binary")

model += x1*100000 + x2*300000 +y*800000

model+= x1*15 + x2*50 >=120
model+= x1+x2<=5
model+= x2 <= 5*y

model.solve()

print("Статус решения:", pulp.LpStatus[model.status])
print(f"Обычные серверы:", {x1.varValue})
print(f"Супер серверы:", {x2.varValue})
print(f"Чиллер:", {y.varValue})
print(f"Стоиммость:", pulp.value(model.objective))

