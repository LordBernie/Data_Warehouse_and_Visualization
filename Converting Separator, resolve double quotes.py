import csv
import os

folder_script = os.path.dirname(os.path.abspath(__file__))
input_file = os.path.join(folder_script, "")
output_file = os.path.join(folder_script, "")

total_rows = 0
changed_rows = 0

with open(input_file, 'r', encoding='utf-8') as f_in, \
     open(output_file, 'w', encoding='utf-8', newline='') as f_out:
    
    reader = csv.reader(f_in, delimiter=',')
    
    writer = csv.writer(f_out, delimiter=';')
    
    for rows in reader:
        total_rows += 1
        cleaned_row = []
        Modified = False

        for column in rows:
            if '"' in column:
                new_column = column.replace('"', "'")
                Modified = True
            else:
                new_column = column
            cleaned_row.append(new_column)
        
        if Modified:
            changed_rows += 1
            
        writer.writerow(cleaned_row)

print(f"Total: {total_rows}")
print(f"Changed: {changed_rows}")
print(f"% Changed: {(changed_rows / total_rows * 100):.2f}%")


