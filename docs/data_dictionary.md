
# Data Dictionary

## Project: Equipment and Asset Checkout Register

A data dictionary describes the fields, data types, and validation rules used in the project.

## 1. Asset Class

| Field Name | Data Type | Description | Required |
|---|---|---|---|
| asset_id | String | Unique asset identification | Yes |
| name | String | Name of the asset | Yes |
| description | String | Asset details | Yes |
| status | String | Available, Issued, or Maintenance | Yes |

## 2. Person Class

| Field Name | Data Type | Description | Required |
|---|---|---|---|
| person_id | String | Unique person identification | Yes |
| name | String | Student or staff name | Yes |
| department | String | Department name | Yes |
| role | String | Student or Staff | Yes |

## 3. Checkout Class

| Field Name | Data Type | Description | Required |
|---|---|---|---|
| checkout_id | String | Unique checkout identification | Yes |
| asset_id | String | ID of issued asset | Yes |
| person_id | String | ID of borrowing person | Yes |
| issue_date | Date | Date of issuing asset | Yes |
| due_date | Date | Expected return date | Yes |
| return_date | Date | Actual return date | No |

## 4. Maintenance Class

| Field Name | Data Type | Description | Required |
|---|---|---|---|
| maintenance_id | String | Unique maintenance identification | Yes |
| asset_id | String | ID of asset under maintenance | Yes |
| issue_description | String | Description of the problem | Yes |
| status | String | Pending, In Progress, Completed | Yes |
| date | Date | Maintenance record date | Yes |

## 5. Validation Rules

1. All IDs must be unique.
2. Required fields cannot be empty.
3. Names must contain valid text.
4. Dates must follow a valid date format.
5. Asset status must use permitted values.
6. Person role must be Student or Staff.
7. Return date is optional until the asset is returned.
8. Asset ID and Person ID must refer to existing records.
