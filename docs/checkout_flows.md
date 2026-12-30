# Asset Checkout Flows

## 1. Valid Flow

1. Administrator registers an asset in the system.
2. Student requests the asset.
3. System checks whether the asset is available.
4. System verifies the student details.
5. System records the checkout date.
6. System assigns a due date.
7. Asset status changes from `Available` to `Checked Out`.
8. System displays a successful checkout message.

## 2. Invalid Flow

| Situation | Expected System Response |
|---|---|
| Asset ID does not exist | Display asset not found |
| Asset is already checked out | Reject checkout |
| Student ID does not exist | Display invalid student |
| Asset is under maintenance | Reject checkout |
| Required information is missing | Ask for valid information |

## 3. Expected System Behaviour

- The system should validate asset and student details.
- The system should prevent duplicate checkout.
- The system should reject unavailable assets.
- The system should display appropriate error messages.
- The system should update asset status after successful checkout.

## 4. Business Rules

- Only registered assets can be checked out.
- Only registered users can borrow assets.
- An already checked-out asset cannot be checked out again.
- Assets under maintenance cannot be borrowed.
- Every checkout must have an issue date and due date.
- Returning an asset should update its availability status.