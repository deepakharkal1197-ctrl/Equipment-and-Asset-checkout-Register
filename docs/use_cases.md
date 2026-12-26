# Use Cases and Project Scope

## 1. Project Overview

The Equipment and Asset Checkout Register is a
Python-based application designed to manage equipment
and assets assigned to staff and students.

The system maintains asset records, tracks asset
checkout and return activities, identifies overdue
assets, and records maintenance information.

## 2. Actors (Users)

The main actors involved in the system are:

1. **Administrator:** Registers assets, manages asset records, assigns assets, records returns, checks overdue assets and manages maintenance records.

2. **Staff:** Receives and uses assigned assets and returns them when required.

3. **Students:** Receives and uses assigned assets and returns them when required.

4. **Maintenance Team:** Handles damaged or faulty assets and updates maintenance records.

## 3. Use Case 1: Asset Registration

**Actor:** Administrator

**Description:** The administrator registers a new physical asset in the system.

**Preconditions:**
- The application is running.
- The administrator has access to the system.
- The asset has a unique asset ID.

**Main Flow:**
1. Administrator selects the Register Asset option.
2. Administrator enters the asset ID.
3. Administrator enters the asset name.
4. Administrator enters the asset description.
5. Administrator selects the initial status as Available.
6. System validates all required fields.
7. System checks whether the asset ID already exists.
8. System saves the asset information.
9. System displays a successful registration message.

**Alternative Flow:**
- If the asset ID already exists, the system rejects registration.
- Administrator is asked to enter a different asset ID.
- If any required field is empty, the system displays an error.
- If an invalid status is entered, the system rejects the information.

**Postcondition:**
The new asset is registered with its unique ID and Available status.

## 4. Use Case 2: Asset Checkout

**Actor:** Administrator

**Description:** The administrator issues an available asset to a student or staff member.

**Preconditions:**
- The application is running.
- The administrator has access to the system.
- The asset is already registered in the system.
- The person is already registered in the system.
- The asset status is Available.

**Main Flow:**
1. Administrator selects the Checkout Asset option.
2. Administrator enters a unique checkout ID.
3. Administrator enters the asset ID.
4. Administrator enters the person ID.
5. Administrator enters the issue date.
6. Administrator enters the due date.
7. System validates all required information.
8. System checks whether the asset exists and is Available.
9. System checks whether the person exists.
10. System saves the checkout record.
11. System changes the asset status from Available to Issued.
12. System displays a successful checkout message.

**Alternative Flow:**
- If the asset ID does not exist, the system displays an error.
- If the asset is already Issued or under Maintenance, the system rejects the checkout.
- If the person ID does not exist, the system displays an error.
- If the checkout ID already exists, the system asks for a different ID.
- If any required information is invalid or empty, the system rejects the checkout.
- If the due date is earlier than the issue date, the system rejects the dates.

**Postcondition:**
The checkout record is saved, and the asset status changes to Issued.

## 5. Use Case 3: Asset Return

**Actor:** Administrator

**Description:** The administrator records the return of an issued asset by a student or staff member.

**Preconditions:**
- The application is running.
- The administrator has access to the system.
- The asset is already registered.
- The asset has an active checkout record.
- The asset status is Issued.

**Main Flow:**
1. Administrator selects the Return Asset option.
2. Administrator enters the checkout ID.
3. System retrieves the checkout record.
4. System verifies that the asset is currently Issued.
5. Administrator checks the condition of the returned asset.
6. Administrator enters the return date.
7. System updates the return date in the checkout record.
8. If the asset is in good condition, the system changes its status to Available.
9. System displays a successful return message.

**Alternative Flow:**
- If the checkout ID does not exist, the system displays an error.
- If the asset has already been returned, the system rejects the return operation.
- If the asset is damaged, the system changes its status to Maintenance instead of Available.
- If the return date is invalid, the system displays an error.

- If the asset is damaged, the system changes its status to Maintenance, and the administrator records the problem using the Maintenance Management option.

**Postcondition:**
The return date is recorded, and the asset status is updated according to its condition.

## 6. Use Case 4: Overdue Asset Tracking

**Actor:** Administrator

**Description:** The system identifies assets that have not been returned by their due dates and displays the overdue records to the administrator.

**Preconditions:**
- The application is running.
- The administrator has access to the system.
- Checkout records are available in the system.

**Main Flow:**
1. Administrator selects the View Overdue Assets option.
2. System checks all active checkout records.
3. System compares the current date with the due date.
4. System checks whether the return date is empty.
5. System identifies assets whose due dates have passed and have not been returned.
6. System displays the overdue asset details, including asset ID, person ID, issue date and due date.

**Alternative Flow:**
- If no overdue assets are found, the system displays a message saying No Overdue Assets.
- If an asset has already been returned, it is not displayed in the overdue list.
- If a due date is invalid, the system handles the record as invalid.

**Postcondition:**
The administrator can view the list of overdue assets and identify which assets have not been returned on time.

## 7. Use Case 5: Maintenance Management

**Actor:** Administrator / Maintenance Team

**Description:** The system allows the administrator to record damaged or faulty assets and track their maintenance progress.

**Preconditions:**
- The application is running.
- The asset is already registered in the system.
- The asset requires maintenance.

**Main Flow:**
1. Administrator selects the Maintenance Management option.
2. Administrator enters a unique maintenance ID.
3. Administrator enters the asset ID.
4. Administrator enters the problem description.
5. Administrator enters the maintenance date.
6. System validates all required information.
7. System saves the maintenance record with Pending status.
8. System changes the asset status to Maintenance.
9. Maintenance Team repairs the asset.
10. Maintenance status is updated to In Progress during repair.
11. After successful repair, maintenance status is changed to Completed.
12. System changes the asset status to Available.
13. System displays a successful maintenance update message.

**Alternative Flow:**
- If the asset ID does not exist, the system displays an error.
- If the maintenance ID already exists, the system asks for a different ID.
- If required information is missing, the system rejects the record.
- If the repair is not completed, the maintenance status remains Pending or In Progress.
- If the asset is not ready for use after repair, its status remains Maintenance.

**Postcondition:**
The maintenance record is saved and updated. After successful repair, the asset becomes Available for checkout.

## 8. Project Scope

### In-Scope Features

The following features are included in the project:

1. Register new assets.
2. Maintain asset information.
3. Register staff and student details.
4. Issue available assets to staff and students.
5. Record asset return dates.
6. Update asset status after checkout and return.
7. Identify and display overdue assets.
8. Record maintenance details of damaged assets.
9. Track maintenance progress.
10. Update asset status after successful maintenance.

### Out-of-Scope Features

The following features are not included in the current project version:

1. Online payment processing.
2. Automatic email or SMS notifications.
3. Integration with external inventory management systems.
