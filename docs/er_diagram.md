# Entity Relationship Diagram

## 1. Entities

- Users
- Equipment
- Checkout Records
- Maintenance Records
## 2. Entity Relationships

1. One user can have many checkout records.
2. One equipment asset can have many checkout records over time.
3. One equipment asset can have many maintenance records.
4. Each checkout record belongs to one user and one equipment asset.
5. Each maintenance record belongs to one equipment asset.

## 3. Primary Keys and Foreign Keys

### Primary Keys (PK)

A Primary Key uniquely identifies each record in a table.

- Users: `person_id` (PK)
- Equipment: `asset_id` (PK)
- Checkout Records: `checkout_id` (PK)
- Maintenance Records: `maintenance_id` (PK)

### Foreign Keys (FK)

A Foreign Key connects one table to another table.

- Checkout Records: `person_id` (FK) references `Users.person_id`.
- Checkout Records: `asset_id` (FK) references `Equipment.asset_id`.
- Maintenance Records: `asset_id` (FK) references `Equipment.asset_id`.

### Uniqueness Constraints

- Every `person_id` must be unique.
- Every `asset_id` must be unique.
- Every `checkout_id` must be unique.
- Every `maintenance_id` must be unique.
- An equipment asset cannot have more than one active checkout at the same time.

```mermaid
erDiagram
    USERS ||--o{ CHECKOUT_RECORDS : has
    EQUIPMENT ||--o{ CHECKOUT_RECORDS : involved_in
    EQUIPMENT ||--o{ MAINTENANCE_RECORDS : has

    USERS {
        int person_id PK
    }

    EQUIPMENT {
        int asset_id PK
    }

    CHECKOUT_RECORDS {
        int checkout_id PK
        int person_id FK
        int asset_id FK
    }

    MAINTENANCE_RECORDS {
        int maintenance_id PK
        int asset_id FK
    }
```