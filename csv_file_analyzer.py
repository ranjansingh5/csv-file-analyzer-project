def read_csv(filename):
    with open(filename, 'r') as file:
        lines = file.readlines()

    headers = lines[0].strip().split(",")
    data = []

    for line in lines[1:]:
        values = line.strip().split(",")
        row = dict(zip(headers, values))
        data.append(row)

    return headers, data

def analyze_data(headers, data):
    print("\n📊 CSV File Analysis")
    print("Total Rows:", len(data))
    print("Columns:", headers)

    for header in headers:
        print(f"\nColumn: {header}")
        values = [row[header] for row in data]
        print("Unique Values:", set(values))

def main():
    filename = input("Enter CSV file name: ")
    try:
        headers, data = read_csv(filename)
        analyze_data(headers, data)
    except FileNotFoundError:
        print("❌ File not found!")

main()


