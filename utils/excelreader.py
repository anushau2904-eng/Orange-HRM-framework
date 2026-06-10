from openpyxl import load_workbook

class ExcelReader:

    @staticmethod
    def get_user_data(file_path):

        workbook = load_workbook(file_path)
        sheet = workbook.active

        users = []

        for row in sheet.iter_rows(min_row=2, values_only=True):
            users.append({
                "role": row[0],
                "employee_name": row[1],
                "status": row[2],
                "username": row[3],
                "password": row[4]             
            })

        return users