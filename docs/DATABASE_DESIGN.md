# Database Design – Equipment and Asset Checkout Register

## 1. Asset Table

**Purpose:** Stores information about equipment.

| Field Name | Data Type | Description |
|---|---|---|
| asset_id | TEXT | Primary Key, Unique ID of asset |
| name | TEXT | Name of equipment |
| category | TEXT | Equipment category |
| description | TEXT | Details about equipment |
| status | TEXT | Available, Issued or Under Maintenance |
| condition | TEXT | Good, Damaged or Needs Repair |

## 2. Person Table

**Purpose:** Stores information about students and staff.

| Field Name | Data Type | Description |
|---|---|---|
| person_id | TEXT | Primary Key, Unique ID of person |
| name | TEXT | Person's name |
| role | TEXT | Student or Staff |
| department | TEXT | Department name |
| email | TEXT | Email address |

## 3. Checkout Table

**Purpose:** Stores equipment checkout and return records.

| Field Name | Data Type | Description |
|---|---|---|
| checkout_id | INTEGER | Primary Key |
| asset_id | TEXT | Foreign Key referencing Asset |
| person_id | TEXT | Foreign Key referencing Person |
| checkout_date | TEXT | Date of equipment checkout |
| due_date | TEXT | Expected return date |
| return_date | TEXT | Actual return date |

## 4. Maintenance Table

**Purpose:** Stores equipment repair and maintenance records.

| Field Name | Data Type | Description |
|---|---|---|
| maintenance_id | INTEGER | Primary Key |
| asset_id | TEXT | Foreign Key referencing Asset |
| issue | TEXT | Description of the problem |
| maintenance_date | TEXT | Date of maintenance |
| status | TEXT | Pending, In Progress or Completed |

## 5. Database Relationships

1. One Asset can have multiple Checkout records.
2. One Person can have multiple Checkout records.
3. One Asset can have multiple Maintenance records.
4. Checkout and Maintenance tables use asset_id as a Foreign Key.
5. Checkout table uses person_id as a Foreign Key.

## 6. Database Technology

**Database:** SQLite

**Purpose:** To store and manage asset, person, checkout and maintenance information.