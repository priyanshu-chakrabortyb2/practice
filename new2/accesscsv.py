import csv

with open("mypy/read.csv","r") as rcsv:
    csv_reader=csv.reader(rcsv)
    # print(csv_reader)
    fields=next(csv_reader);
    print(fields)
    # for line in csv_reader:
    #     print(line)
    with open("mypy/write.csv","w") as wcsv:
     csv_writer=csv.writer(wcsv)
     csv_writer.writerow(fields)
     csv_writer.writerows(csv_reader)


