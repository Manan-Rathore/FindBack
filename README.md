# FindBack
FindBack is a Python-based Smart Lost and Found Management System designed for university campuses. It allows users to report, search, and recover lost belongings using a rule-based matching algorithm. The system features CSV data storage, percentage-based matching, claim confirmation, undo claims, and statistical analysis
## 🚀 Features

- 📝 **Lost Item Reporting** – Register lost belongings with detailed information.
- 📦 **Found Item Reporting** – Record items found within the university campus.
- 🔍 **Smart Search** – Search records using case-insensitive keywords.
- 🤖 **Intelligent Matching Algorithm** – Automatically identify potential matches using weighted rule-based scoring.
- 📊 **Percentage-Based Matching** – Rank potential matches using similarity scores out of 100%.
- ✅ **Claim Management** – Confirm item recovery and update claim status.
- 🔄 **Undo Claim** – Reopen accidentally claimed items.
- 📍 **Holder Details Update** – Update the current holder's contact information and item location.
- 💾 **Persistent Data Storage** – Store and retrieve records using a centralized CSV database.
- 🆔 **Unique Item IDs** – Automatically assign unique identification numbers.
- 📈 **Statistics and Analytics** – Display item counts, category distributions, and recovery rates.
- 📅 **Date Validation** – Validate calendar dates.
- 📱 **Phone Number Validation** – Accept correctly formatted 10-digit phone numbers.
- 🛡️ **Exception Handling** – Handle invalid inputs and missing database files.
- 🖥️ **Interactive CLI** – Simple and user-friendly menu-driven interface.
- 🧩 **Modular Architecture** – Organized and reusable Python functions.
- ⚙️ **Object-Oriented Programming** – Implements classes, objects, inheritance, and encapsulation.
- 📚 **Lightweight Application** – Requires no external Python packages.

## 🛠️ Technologies Used

- Python 3
- CSV File Handling
- Datetime Library
- Object-Oriented Programming (OOP)
- Rule-Based Matching Algorithm
- Command-Line Interface (CLI)

## 🧠 Matching Algorithm

| Matching Parameter | Maximum Score |
|---|---:|
| Item Category | 30% |
| Item Name | 25% |
| Colour | 15% |
| Location | 15% |
| Date Proximity | 10% |
| Description | 5% |
| **Total** | **100%** |

## 🔮 Future Enhancements

- Graphical User Interface (GUI)
- AI-powered image matching
- Email and SMS notifications
- QR code integration
- User authentication
- Cloud database integration
- Mobile application support
- University-wide deployment
