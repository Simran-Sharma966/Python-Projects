#working with the CSV files
import csv
with open("./weather_data.csv") as weather:
    data = csv.reader(weather)
    print(data)
    temperatures = []
    for row in data:
        if row[1] != "temp" :
            temperatures.append(int(row[1]))
    print(temperatures)

    import panda





