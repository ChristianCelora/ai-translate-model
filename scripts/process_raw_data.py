import sys
import os

DATA_TRAIN_RAW_PATH = "data/training/raw"
DATA_TRAIN_PROCESSED_PATH = "data/training/processed"

'''
Input data txt file format:
    English + TAB + The Other Language + TAB + Attribution
'''
def process_raw_data(raw_data_filename: str) -> None:
    filename = os.path.join(DATA_TRAIN_RAW_PATH, raw_data_filename)
    processed_filename = os.path.join(DATA_TRAIN_PROCESSED_PATH, raw_data_filename)
    duplicates_check = {}
    with open(filename, 'r') as file:
        with open(processed_filename, 'w') as processed_file:
            while line := file.readline():
                processed_line = process_line(line)
                hashed_line = hash(processed_line)
                if processed_line is None or duplicates_check.get(hashed_line) is not None:
                    continue
                
                processed_file.write(processed_line)
                duplicates_check[hashed_line] = True
    
    print(f"Processed {len(duplicates_check)} lines. Stored in {processed_filename}")

def process_line(line: str) -> str | None:
    # remove noise - keep only useful data
    line = line.strip()
    values = line.split('\t')
    if len(values) != 3:
        return None
    english = values[0]
    other_language = values[1]

    # strip any characters that are not letters
    english = ''.join(filter(str.isalpha, english))
    other_language = ''.join(filter(str.isalpha, other_language))

    # format lines
    formatted_line = f"{english.lower()},{other_language.lower()}"
    
    return formatted_line;

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python process_raw_data.py <filename>")
        sys.exit(1)
    process_raw_data(sys.argv[1])
