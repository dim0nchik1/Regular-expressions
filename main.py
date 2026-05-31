import csv
import re



def open_file(file):
    with open(file, encoding='utf-8') as f:
        rows = csv.reader(f, delimiter=',')
        list_row = []
        for row in list(rows):
            word = ' '.join(row[:3]).split(' ')
            result = [word[0],word[1],word[2],row[3],row[4],row[5],row[6]]
            list_row.append(result)
        return list_row

def list_number(file):
    pattern = r'(\+7|8)[\s|\(]*(\d{3})[\)|-]*[\s]*(\d{3})\-*(\d{2})\-*(\d{2})[\s]*\(*(доб.)*\s*(\d{4})*\)*'
    repl = r'+7(\2)\3-\4-\5 \6\7'
    list_row = []
    for new_file in file:
        new_number = re.sub(pattern, repl, ','.join(new_file))
        list_row.append(new_number.split(','))
    return list_row


def double_name(file):
    for new_file in file:
        first_name = new_file [0]
        last_name = new_file [1]
        for new_item in file:
            new_first_name = new_item[0]
            new_last_name = new_item[1]
            if first_name == new_first_name and last_name == new_last_name:
                if new_file [2] == "": new_file [2] = new_item[2]
                if new_file [3] == "": new_file [3] = new_item[3]
                if new_file [4] == "": new_file [4] = new_item[4]
                if new_file [5] == "": new_file [5] = new_item[5]
                if new_file [6] == "": new_file [6] = new_item[6]
    new_list = []
    for new_file in file:
        if new_file not in new_list:
            new_list.append(new_file)
    return new_list


def write_file(file):
    with open('phonebook.csv', 'w' , encoding='utf-8') as f:
        datawriter = csv.writer(f, delimiter=',')
        datawriter.writerows(file)



write_file(double_name(list_number(open_file('phonebook_raw.csv'))))


