import csv
import os

def read_ideas(input_file="ideas.csv"):
    """
    Reads ideas and prompts from a CSV file.

    Args:
        input_file (str): The path to the input CSV file.

    Returns:
        tuple: A tuple containing:
            - list: The header row of the CSV.
            - list: A list of rows, where each row is a list of strings.
    """
    if not os.path.exists(input_file):
        print(f"Error: Input file not found at '{input_file}'")
        return None, None

    with open(input_file, mode='r', encoding='utf-8') as infile:
        reader = csv.reader(infile)
        try:
            header = next(reader)
            data = [row for row in reader]
            print(f"Successfully read {len(data)} ideas from '{input_file}'.")
            return header, data
        except StopIteration:
            print(f"Error: The file '{input_file}' is empty.")
            return None, None


def write_results(output_file, results):
    """
    Writes the generated results to a new CSV file.

    The results list should contain dictionaries with keys 'Idea', 'Prompt', and 'Response'.

    Args:
        output_file (str): The path for the output CSV file.
        results (list): A list of dictionaries to write to the file.
    """
    if not results:
        print("No results to write.")
        return

    # The fieldnames should match the keys in the results dictionaries.
    fieldnames = ['Idea', 'Prompt', 'Response']

    with open(output_file, mode='w', newline='', encoding='utf-8') as outfile:
        writer = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(results)

    print(f"Successfully wrote {len(results)} results to '{output_file}'.")

