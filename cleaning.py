data = [10, 20, None, 40, None, 60]

cleaned_data = []

for value in data:
    if value is not None:
        cleaned_data.append(value)

print(cleaned_data)