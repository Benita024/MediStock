@'
# Changelog

All notable project changes are documented here.

## [Unreleased] — 17 December 2026

### Added
- Batch Management API for creating and retrieving medicine batches.
- Batch validation for medicine references, supplier references, dates, quantities and unit costs.
- Atomic batch creation with initial stock receipt transactions.
- Stock transaction audit records.
- MongoDB indexes for batch uniqueness and initial receipt protection.
- MongoDB replica set configuration for transaction support.

### Improved
- Duplicate batch error handling.
- Expiry date validation.
- Unit cost validation to reject non-finite values.
- Transaction error logging and rollback protection.

### Verified
- Batch retrieval and creation.
- Duplicate batch rejection.
- Expired batch rejection.
- Infinite unit cost rejection.
- Existing batch and stock transaction record counts.
'@ | Add-Content -Path CHANGELOG.md -Encoding UTF8