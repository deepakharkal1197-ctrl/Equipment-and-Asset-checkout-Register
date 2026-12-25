
# Software Requirements Specification (SRS)

## Project Name
Equipment and Asset Checkout Register

## Version
1.0

## 1. Introduction

### 1.1 Purpose
The purpose of this project is to develop a Python-based Equipment and Asset Checkout Register that helps organisations manage equipment records, track issued assets, record returns, and monitor maintenance activities.

### 1.2 Scope
The system will allow administrators to:
- Register new assets.
- View and search assets.
- Register students and staff.
- Issue assets to registered people.
- Record returned assets.
- Check asset availability.
- Track overdue assets.
- Manage maintenance records.

### 1.3 Intended Users
- Administrator
- College staff
- Students

## 2. Functional Requirements

FR1: The system shall allow administrators to register new assets.

FR2: The system shall display all registered assets.

FR3: The system shall allow searching assets using asset ID.

FR4: The system shall allow issuing assets to registered people.

FR5: The system shall record asset return details.

FR6: The system shall display available assets.

FR7: The system shall identify overdue assets.

FR8: The system shall allow updating maintenance status.

FR9: The system shall maintain maintenance history.

FR10: The system shall prevent double checkout of assets.

## 3. Non-Functional Requirements

1. The application should be easy to use.
2. The system should respond quickly to user requests.
3. Data should be stored reliably.
4. Invalid inputs should be handled properly.
5. The application should be maintainable.
6. Only authorised users should manage records.

## 4. Business Rules

1. Every asset must have a unique ID.
2. An issued asset cannot be issued again.
3. An asset under maintenance cannot be issued.
4. Only registered people can borrow assets.
5. Only issued assets can be returned.
6. Return date cannot be earlier than issue date.
7. Every checkout must have a due date.
8. Asset status must update after issuing or returning.
9. Invalid asset IDs must be rejected.
10. Maintenance records must be linked to existing assets.

## 5. Data Requirements

The system will contain four main classes:

### Asset
- asset_id
- name
- description
- status

### Person
- person_id
- name
- department
- role

### Checkout
- checkout_id
- asset_id
- person_id
- issue_date
- due_date
- return_date

### Maintenance
- maintenance_id
- asset_id
- issue_description
- status
- date

## 6. System Requirements

### Software
- Python 3
- Visual Studio Code
- Git
- GitHub

### Hardware
- Computer or laptop
- Minimum 4 GB RAM
- Internet connection

## 7. Expected Outcome

The final application should provide an organised way to register assets, manage checkout and return operations, identify overdue equipment, and maintain equipment maintenance records.

## 8. Future Enhancements

- Graphical user interface.
- Database integration.
- User login and authentication.
- Automatic email reminders for overdue assets.
- Report generation.
