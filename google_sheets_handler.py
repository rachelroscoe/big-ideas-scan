import gspread

def get_sheet(spreadsheet_name, credentials_file="credentials.json"):
    """
    Authenticates with Google and opens the specified spreadsheet.

    Args:
        spreadsheet_name (str): The name of the Google Sheet.
        credentials_file (str): The path to the service account JSON file.

    Returns:
        gspread.Spreadsheet: The spreadsheet object, or None if an error occurs.
    """
    try:
        gc = gspread.service_account(filename=credentials_file)
        spreadsheet = gc.open(spreadsheet_name)
        print(f"Successfully opened Google Sheet: '{spreadsheet_name}'")
        return spreadsheet
    except gspread.exceptions.SpreadsheetNotFound:
        print(f"Error: Spreadsheet '{spreadsheet_name}' not found.")
        return None
    except Exception as e:
        print(f"An error occurred while accessing Google Sheets: {e}")
        return None

def read_data(worksheet):
    """
    Reads all data from a given worksheet.

    Args:
        worksheet (gspread.Worksheet): The worksheet object to read from.

    Returns:
        tuple: A tuple containing the header row and the data rows.
    """
    try:
        data = worksheet.get_all_values()
        if not data:
            print("Worksheet is empty.")
            return None, None
        
        header = data[0]
        rows = data[1:]
        print(f"Successfully read {len(rows)} ideas from worksheet '{worksheet.title}'.")
        return header, rows
    except Exception as e:
        print(f"Failed to read data from worksheet: {e}")
        return None, None

def setup_results_sheet(spreadsheet, sheet_name, header, ideas_column):
    """
    Creates/clears a results sheet and sets it up with the header and ideas column.

    Args:
        spreadsheet (gspread.Spreadsheet): The spreadsheet to write to.
        sheet_name (str): The name for the results worksheet.
        header (list): The header row to write.
        ideas_column (list): A list of the ideas for the first column.

    Returns:
        gspread.Worksheet: The newly created or cleared worksheet object.
    """
    try:
        try:
            worksheet = spreadsheet.worksheet(sheet_name)
            worksheet.clear()
            print(f"Cleared existing data in '{sheet_name}'.")
        except gspread.exceptions.WorksheetNotFound:
            worksheet = spreadsheet.add_worksheet(title=sheet_name, rows=1, cols=1)
            print(f"Created new worksheet: '{sheet_name}'.")

        # Prepare the initial data grid (header + ideas in the first column)
        num_rows = len(ideas_column) + 1
        num_cols = len(header)
        grid = [['' for _ in range(num_cols)] for _ in range(num_rows)]
        grid[0] = header
        for i, idea in enumerate(ideas_column):
            grid[i+1][0] = idea

        # Write the whole grid at once for efficiency
        worksheet.update('A1', grid)
        print(f"Set up '{sheet_name}' with header and ideas.")
        return worksheet

    except Exception as e:
        print(f"Failed to set up results sheet: {e}")
        return None

def update_cell(worksheet, row, col, value):
    """
    Updates a single cell in the worksheet.

    Args:
        worksheet (gspread.Worksheet): The worksheet object.
        row (int): The row number (1-indexed).
        col (int): The column number (1-indexed).
        value (str): The value to write in the cell.
    """
    try:
        worksheet.update_cell(row, col, value)
        print(f"  -> Updated cell ({row}, {col}).")
    except Exception as e:
        print(f"  -> Failed to update cell ({row}, {col}): {e}")
