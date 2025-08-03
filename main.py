# Import functions from our updated Google Sheets handler and the Gemini client
import gspread # <-- ADDED THIS LINE TO FIX THE ERROR
from google_sheets_handler import get_sheet, read_data, setup_results_sheet, update_cell
from gemini_client import get_gemini_response

def process_google_sheet(spreadsheet_name, input_sheet_name, output_sheet_name):
    """
    Main function to read from a Google Sheet, process with Gemini, and write back
    in a matrix format to a new sheet.
    """
    print("--- Starting Google Sheets Idea Processing Workflow ---")

    # 1. Connect to Google Sheets and get the spreadsheet
    spreadsheet = get_sheet(spreadsheet_name)
    if not spreadsheet:
        return

    # Get the specific input worksheet by name, or default to the first one
    try:
        input_worksheet = spreadsheet.worksheet(input_sheet_name)
    except gspread.exceptions.WorksheetNotFound:
        print(f"Warning: Input sheet '{input_sheet_name}' not found. Using the first sheet instead.")
        input_worksheet = spreadsheet.sheet1

    # 2. Read the data from the input worksheet
    header, data = read_data(input_worksheet)
    if not header or not data:
        return

    # Extract the ideas column to pre-populate the results sheet
    ideas_column = [row[0] for row in data]

    # 3. Set up the results sheet with the header and ideas
    results_worksheet = setup_results_sheet(spreadsheet, output_sheet_name, header, ideas_column)
    if not results_worksheet:
        print("Failed to set up the results worksheet. Aborting.")
        return

    prompt_headers = header[1:]

    # 4. Iterate over each idea (row)
    for i, row_data in enumerate(data):
        idea_text = row_data[0]
        if not idea_text.strip():
            continue

        print(f"\nProcessing Idea {i+1}/{len(data)}: '{idea_text}'")

        # 5. Iterate over each prompt (column) for the current idea
        for j, prompt_template in enumerate(prompt_headers):
            final_prompt = f"{prompt_template}: \"{idea_text}\""
            print(f"  -> Applying prompt: '{prompt_template}'...")

            response_text = get_gemini_response(final_prompt)

            # Calculate the target cell's row and column
            # Row index is i + 2 (for 1-based index and header row)
            # Col index is j + 2 (for 1-based index and 'Idea' column)
            target_row = i + 2
            target_col = j + 2

            # 6. Write the response to the specific cell in the results sheet
            # This is the part that updates the sheet one result at a time.
            update_cell(results_worksheet, target_row, target_col, response_text.strip())

    print("\n--- Workflow Finished ---")


if __name__ == "__main__":
    # IMPORTANT: Change these names to match your Google Sheet
    process_google_sheet(
        spreadsheet_name="Big Ideas Scan", # <-- UPDATED THIS LINE
        input_sheet_name="Inputs",  # The name of the sheet with your ideas
        output_sheet_name="Results" # The name for the output sheet
    )
