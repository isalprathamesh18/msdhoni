import csv

with open("C:\\Users\\Lenovo\\Documents\\newpython\\__pycache__\\names.csv", "r") as csv_file:
    csv_reader = csv.reader(csv_file)

    with open("C:\\Users\\Lenovo\\Documents\\newpython\\__pycache__\\new_names.csv", "w", newline='') as new_file:
        csv_writer = csv.writer(new_file, delimiter='-')

        for line in csv_reader:
            csv_writer.writerow(line)

# import csv

# with open("C:\\Users\\Lenovo\\Documents\\newpython\\__pycache__\\names.csv", "r") as csv_file:
#     csv_reader = csv.DictReader(csv_file)

#     with open("C:\\Users\\Lenovo\\Documents\\newpython\\__pycache__\\new_names.csv", "w", newline='') as new_file:
#         fieldnames=['first_name','last_name']

#         csv_writer = csv.DictWriter(new_file,fieldnames=fieldnames, delimiter='\t')

#         csv_writer.writeheader()
          
#         for line in csv_reader:
#             if 'email' in line:
#              del line['email']
#             csv_writer.writerow(line) 