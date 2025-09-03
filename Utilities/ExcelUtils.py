
#Required to read data from excel files as part of data driven testing
import openpyxl


def get_row_count(path,sheet_name):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheet_name]
    return sheet.max_row


def get_column_count(path,sheet_name):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheet_name]
    return sheet.max_column

def get_cell_data(path,sheet_name,row_number,column_number):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheet_name]
    return sheet.cell(row_number,column_number).value   # If we dont use this value it will only return cell id

# for writing data into excel
def set_cell_data(path,sheet_name,row_number,column_number,data):
    workbook = openpyxl.load_workbook(path)
    sheet = workbook[sheet_name]
    sheet.cell(row_number, column_number).value=data
    workbook.save(path)

#Instead of hardcoding & passing the set of data one by one, we can directly write some code so that data is directly picked from the excel file
def get_data(path,sheet_name):
    final_list=[]                                                   #It is a list of list, so basically in this list there will be child list depending on the seat of data
    workbook=openpyxl.load_workbook(path)                           #It returns the workbook
    sheet = workbook[sheet_name]                                    #Will return the sheet
    total_row= sheet.max_row
    total_column= sheet.max_column

    for r in range(2,total_row+1):
        row_list=[]
        for c in range(1,total_column+1):
            row_list.append(sheet.cell(row=r,column=c).value)       # will return the value of this particular row & column & we will append it in the list
        final_list.append(row_list)                                 # here we are appending the item present in row list in the final list, so overall 3 list items will be in the final list with username & password pair

    return final_list