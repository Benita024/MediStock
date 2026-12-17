
# MediStock — Development Log

## 12 November 2026

### Work Completed
- Verified development environment:
  - Git 2.54.0
  - Python 3.12.1
  - Node.js 22.14.0
  - npm 10.9.2
- Created the MediStock project directory.
- Initialised the local Git repository.
- Configured Git username and email.
- Created the initial project folder structure.
- Configured .gitignore.
- Created initial documentation files.
- Created the first Git commit.
- Renamed the default branch from master to main.
- Created a public GitHub repository.
- Connected the local repository to GitHub.
- Successfully pushed the initial commit to origin/main.

- Drafted the project README.md.
- Defined initial functional and non-functional requirements.
- Prepared the proposed system architecture.

### Decisions Made
- Adopted Agile development with a lightweight Kanban workflow.
- Selected Git and GitHub for version control.
- Decided to maintain minimal, purpose-driven documentation.
- Selected a public GitHub repository for portfolio visibility.

### Pending Tasks
- Populate README.md.
- Document functional requirements.
- Document initial system architecture.
- Establish a project task board.
- Begin literature review and technical design.

- Design the database schema.
- Define collection structures and data relationships.
- Review and refine the proposed architecture.

### Issues and Blockers
- No major issues encountered.

### Git Checkpoint
- Commit: 5b911e9
- Message: chore: initialise MediStock project structure
- Branch: main



## 13 November 2026

### Subject Project Requirements Identified
- Big Data Analytics: Use Hadoop, MongoDB and Apache Spark.
- Cloud Computing: Host the project on AWS.
- Advanced Machine Learning: Implement an advanced ML algorithm.
- R for Data Science: Requirements pending.

### Initial Integration Decision
- Plan to incorporate the subject requirements into MediStock.
- Each technology must have a meaningful implementation.
- Separate subject deliverables will be maintained if required.
- Final architecture and implementation plan to be updated after reviewing all subject requirements.



## 14 November 2026

### Work Completed
- Reviewed the project direction and clarified its intended value.
- Confirmed continuation of MediStock development.
- Reviewed subject-specific implementation requirements.

### Pending Tasks
- Update project board with subject requirements.
- Complete project README.
- Define functional requirements.
- Design initial system architecture.


## 15 December 2026

### Work Completed
- Set up the Flask backend development environment.
- Installed and configured Flask, Flask-PyMongo, python-dotenv and Flask-CORS.
- Installed and configured MongoDB Community Server.
- Created the MediStock database and medicines collection.
- Established and verified the Flask–MongoDB connection.
- Implemented the medicine creation API with input validation and duplicate-code checking.
- Implemented API endpoints for:
  - Adding a medicine (POST).
  - Retrieving all medicines (GET).
  - Retrieving a medicine by ID (GET).
  - Updating medicine details (PUT).
  - Activating and deactivating medicines (PATCH).
- Tested the implemented endpoints using PowerShell requests.
- Verified medicine creation, retrieval, updating and status changes in MongoDB.
- Created a unique ascending index on `medicine_code` to enforce database-level uniqueness.
- Tested duplicate medicine-code protection.

### Decisions Made
- Separated the MongoDB extension into `app/extensions.py` for reuse across backend modules.
- Adopted soft deactivation instead of permanent deletion to preserve historical inventory records.
- Added database-level unique indexing as an additional safeguard against duplicate medicine codes.

### Pending Tasks
- Review and test additional API validation and error-handling scenarios.
- Update project board and documentation.
- Commit and push backend implementation to GitHub.
- Begin Supplier Management module.

### Issues and Blockers
- No major issues encountered.

## 15 December 2026 — Supplier Management

### Work Completed
- Created the Supplier Management API module.
- Implemented supplier creation with input validation and duplicate-code checking.
- Implemented API endpoints for:
  - Adding a supplier (POST).
  - Retrieving all suppliers (GET).
  - Retrieving a supplier by ID (GET).
  - Updating supplier details (PUT).
  - Activating and deactivating suppliers (PATCH).
- Registered the supplier blueprint with the Flask application.
- Tested all five supplier API operations using PowerShell.
- Verified supplier creation and updates in MongoDB Compass.
- Tested supplier activation and deactivation.
- Confirmed that supplier records retain their historical information when deactivated.

### Decisions Made
- Reused the shared MongoDB extension for supplier operations.
- Adopted soft deactivation to preserve supplier records and their potential inventory relationships.
- Kept supplier codes separate from MongoDB document IDs.

### Pending Tasks
- Add a unique MongoDB index on `supplier_code`.
- Review additional supplier API validation and error-handling scenarios.
- Update the project board.
- Commit and push Supplier Management implementation to GitHub.
- Begin Batch Management module.

### Issues and Blockers
- No major issues encountered.## 16–17 December 2026 — Batch Management and Stock Transaction Foundation
### Work Completed
- Implemented Batch Management API module.
- Implemented batch creation with medicine and supplier reference validation.
- Added batch number validation and duplicate protection.
- Added manufacturing, expiry and receipt date validation.
- Added positive quantity and finite, non-negative unit cost validation.
- Implemented APIs to retrieve all batches and retrieve a batch by ID.
- Configured MongoDB as a single-node replica set to support transactions.
- Implemented atomic batch creation and initial stock receipt recording.
- Added stock transaction records containing quantity changes and timestamps.
- Created a compound unique index on medicine ID and batch number.
- Created a partial unique index to prevent duplicate initial receipt transactions per batch.
- Tested successful batch creation, retrieval, duplicate rejection, expired batch rejection and invalid unit cost rejection.
- Verified two batch records and two corresponding initial stock transactions in MongoDB.
### Decisions Made
- Batch creation and initial stock receipt must be saved atomically.
- Stock transactions will maintain an auditable inventory history.
- Only one INITIAL_RECEIPT transaction is permitted per batch.
- Multiple subsequent stock issue transactions must be permitted.
- Expired batches cannot be received into active inventory.
### Pending Tasks
- Complete final code review and Git commit for Batch Management.
- Implement stock issue transactions using FEFO.
- Prevent negative stock during stock issuing.
- Implement stock transaction retrieval APIs.
- Implement expiry monitoring and alerts.
### Issues and Blockers
- No major blockers. Local MongoDB uses a single-node replica set, which supports transactions but does not provide redundancy.
