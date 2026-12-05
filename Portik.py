
import pandas as pd
import pulp

#Этап 1 Таблица
raw_table= {
    "lot_id": list(range(501, 509)),
    "destination": ["Dubai", "China", "Dubai", "Dubai", "Turkey", "Dubai", "Dubai", "China"],
    "weight_tons": [4.5, 6.0, 3.0, 5.5, 2.5, 2.0, 4.0, 3.5],
    "cost_usd": [1200, 1500, 900, 1600, 700, 650, 1150, 1000],
    "value_usd":[15000, 18000, 11000, 21000, 8000, 7500, 14000, 12000],
    "customs_cleared": [True, True, False, True, True, True, True, True]
}
df = pd.DataFrame(raw_table)

table=(df[
    (df["destination"]=="Dubai")&
    (df["customs_cleared"]==True)]
       .copy())

#Этап 2
#Модель на макс
model = pulp.LpProblem("Delivery", pulp.LpMaximize)

#Список партий
ids=table["lot_id"].tolist()

#Переменные
x=pulp.LpVariable.dicts("per", ids, cat="Binary")

#Словари
weights=dict(zip(table["lot_id"],table["weight_tons"]))
costed=dict(zip(table["lot_id"], table["cost_usd"]))
profits=dict(zip(table["lot_id"], table["value_usd"]))

#Целевая функия
model+=pulp.lpSum([profits[i]*x[i] for i in ids])

#Условия
model+= pulp.lpSum([weights[i]*x[i] for i in ids]) <= 10
model+= pulp.lpSum([costed[i]*x[i] for i in ids])  <= 3000

#Запуск
model.solve()

#Результат
table["selected"]=[int(x[i].varValue) for i in ids]
selected_lot = table[table["selected"]==1]


print(pulp.LpStatus[model.status])
print("\n--- Итоговый план загрузки ---")
print(selected_lot)
print(f"\nМаксимальная ценность груза: {pulp.value(model.objective)} USD")
print(f"Общий вес: {selected_lot ['weight_tons'].sum()} т из 10 т")
print(f"Общая стоимость перевозки: {selected_lot['cost_usd'].sum()} USD из 3000 USD")