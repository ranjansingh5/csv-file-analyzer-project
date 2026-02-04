# 📊 CSV File Analyzer (Pure Python)

## 📌 Description

The **CSV File Analyzer** is a console-based Python application that reads and analyzes data from a CSV file without using any external libraries.
It extracts column headers, counts total rows, and displays unique values for each column to provide quick data insights.

---

## 🔗 Table of Contents

- [Features](feature)
- [Technologies Used](technologies-used)
- [Project Structure](project-structure)
- [Sample CSV File](sample-csv-file)
- [Learning Outcomes](learning-outcomes)
- [Future Enhancements](future-enchancements)
- [Author](author)

---

## 🚀 Features

* Reads any standard CSV file
* Displays total number of rows
* Lists all column names (headers)
* Shows unique values present in each column
* Built using only core Python features

---

## 🧰 Technologies Used

* Python 
* File handling
* Lists and dictionaries
* String manipulation

---

## 📂 Project Structure

```
csv_file_analyzer.py
data.csv   (sample CSV file)
```

---

## ▶ How to Run

1. Ensure Python 3 is installed on your system.
2. Save the code as `csv_file_analyzer.py`.
3. Place your CSV file (e.g., `data.csv`) in the same folder.
4. Open terminal/command prompt in that folder.
5. Run the program:

```bash
python csv_file_analyzer.py
```

6. Enter the CSV file name when prompted.

---

## 📄 Sample CSV File (data.csv)

```
Name,Age,City
Ram,25,Kathmandu
Sita,22,Pokhara
Hari,30,Lalitpur
```

---

## 🖥 Sample Output

```
📊 CSV File Analysis
Total Rows: 3
Columns: ['Name', 'Age', 'City']

Column: Name
Unique Values: {'Ram', 'Sita', 'Hari'}

Column: Age
Unique Values: {'25', '22', '30'}

Column: City
Unique Values: {'Kathmandu', 'Pokhara', 'Lalitpur'}
```

---

## 🎯 Learning Outcomes

This project helps you understand:

* Reading files in Python
* Parsing CSV data manually
* Working with dictionaries and lists
* Performing basic data analysis without libraries

---

## 🔮 Future Enhancements

* Add numeric column analysis (sum, average)
* Handle large CSV files efficiently
* Export analysis results to a report file
* Upgrade using `csv` or `pandas` library later

---

## 👨‍💻 Author

**Ranjan Singh**

📧Email: singhranjano602@gmail.com

🔗[linkedIn](https://www.linkedin.com/in/ranjan-kumar-mahato-699735354/)