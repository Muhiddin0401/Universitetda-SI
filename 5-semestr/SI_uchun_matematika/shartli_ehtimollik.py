import pandas as pd

# Jadvalni DataFrame ko'rinishida yaratamiz
data = {
    'Gripp': ['Ha', 'Ha', 'Yoq', 'Yoq'],
    'Isitma': ['Ha', 'Yoq', 'Ha', 'Yoq'],
    'Son': [30, 10, 20, 40]
}

df = pd.DataFrame(data)

# Jami son
total = df['Son'].sum()

gripp_ha = df[df['Gripp'] == 'Ha']['Son'].sum()
isitma_va_gripp_ha = df[(df['Gripp'] == 'Ha') & (df['Isitma'] == 'Ha')]['Son'].sum()

p_isitma_dan_gripp = isitma_va_gripp_ha / gripp_ha

isitma_ha = df[df['Isitma'] == 'Ha']['Son'].sum()

p_gripp_dan_isitma = isitma_va_gripp_ha / isitma_ha

print(f"P(Isitma | Gripp) = {p_isitma_dan_gripp:.2f}")
print(f"P(Gripp | Isitma) = {p_gripp_dan_isitma:.2f}")