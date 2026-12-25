
# Business Rules

## Project: Equipment and Asset Checkout Register

### 1. Unique Asset ID
Every asset must have a unique asset ID.

### 2. No Double Checkout
An asset that is already issued cannot be issued again.

### 3. Maintenance Restriction
An asset under maintenance cannot be issued.

### 4. Valid Person
Only registered students or staff members can borrow assets.

### 5. Return Validation
Only an issued asset can be returned.

### 6. Valid Return Date
The return date cannot be earlier than the issue date.

### 7. Due Date
A due date must be provided when an asset is issued.

### 8. Status Update
The asset status must automatically update after issuing or returning.

### 9. Invalid Asset ID
The system must reject an asset ID that does not exist.

### 10. Maintenance Records
Every maintenance record must be linked to an existing asset.

### 11. Positive Quantity
Asset quantity cannot be negative.

### 12. Required Information
Important fields such as asset name and asset ID cannot be empty.
