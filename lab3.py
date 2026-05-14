# 20 вариант История поездок такси: 
# №, дата и время начала поездки, дата и время окончания поездки, телефон клиента, дистанция, сумма

import csv
from pathlib import Path




def writeToCsv():
    with open("./data.csv", "a", encoding="utf-8") as file:
        print("формат записи(через пробел): №, дата начала поездки, время, дата окончания поездки,время, телефон клиента, дистанция, сумма, имя_фамилия" )
        query = [i for i in input().split()]
        print(query)
        spamwriter = csv.writer(file,delimiter=" ")
        spamwriter.writerow(query)
    exit()


p = Path("./folderforlab3")
counter = 0
for i in p.iterdir():
    counter +=1
print(counter)




with open("./data.csv", "r", encoding="utf-8",) as file:
    data = csv.DictReader(file, delimiter=" ")
    data_list = []
    for row in data:
        data_list.append(row)

    sortByName = sorted(data_list, key=lambda row: row["Имя_фамилия"])
    print("СОРТИРОВКА ПО ИМЕНИ В АЛФАВИТНОМ ПОРЯДКЕ")
    for row in sortByName:
        print(row)


    sortByCost = sorted(data_list, key=lambda row: row["сумма"])
    print("СОРТИРОВКА ПО ЦЕНЕ ПО ВОЗРАСТАНИЮ")
    for row in sortByCost:
        print(row)
    
    distanceLessThan500 = [row for row in data_list if int(row["дистанция"]) < 500]
    print("Дистанция меньше 500")
    for row in distanceLessThan500:
        print(row)

answer = input("Хотите добавить новую запись в файл?(Y/N)")

if answer.lower() == "y":
    writeToCsv()
else:
    exit()