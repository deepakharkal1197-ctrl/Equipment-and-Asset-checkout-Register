# Class Design – Equipment and Asset Checkout Register

## 1. Asset Class
**Purpose:** Stores information about equipment.

Attributes:
- asset_id
- name
- category
- description
- status
- condition

## 2. Person Class
**Purpose:** Stores information about students and staff.

Attributes:
- person_id
- name
- role
- department
- email

## 3. Checkout Class
**Purpose:** Manages equipment checkout and return records.

Attributes:
- checkout_id
- asset_id
- person_id
- checkout_date
- due_date
- return_date

## 4. Maintenance Class
**Purpose:** Manages equipment repair and maintenance records.

Attributes:
- maintenance_id
- asset_id
- issue
- maintenance_date
- status

## 5. Main Workflow

1. Administrator registers an asset.
2. Student or staff requests equipment.
3. System checks asset availability.
4. Equipment is assigned to the person.
5. Checkout details are stored.
6. Person returns the equipment.
7. System updates asset status.
8. Maintenance details are recorded if required.