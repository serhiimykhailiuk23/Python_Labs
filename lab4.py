import re

LOG_PATTERN = re.compile(r'"\s+\d{3}\s+(\d+)\s+"')

def extract_sent_bytes(log_lines):
    for line in log_lines:
        match = LOG_PATTERN.search(line)

        if match:
            yield int(match.group(1))

def calculate_sent_bytes(file_path):
    with open(file_path, "r", encoding="utf-8") as log_file:
        return sum(extract_sent_bytes(log_file))
    
def main():
    log_file_path = "nginx_log.txt"

    total_bytes = calculate_sent_bytes(log_file_path)

    print(f"Total sent bytes: {total_bytes}")

if __name__ == "__main__":
    main()