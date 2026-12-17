
# MediStock — Project Board

## To Do

### Backend Development
- [ ] Final review and commit Batch Management module
- [ ] Implement stock issue transactions using FEFO
- [ ] Implement stock transaction retrieval API
- [ ] Prevent negative stock during issuing
- [ ] Implement expiry monitoring and alerts
- [ ] Implement inventory dashboard APIs
- [ ] Implement demand forecasting APIs
- [ ] Implement demand shift detection
- [ ] Implement replenishment decision support

### Research
- [ ] Build literature review matrix
- [ ] Refine research question and methodology
- [ ] Design synthetic inventory datasets
- [ ] Implement inventory simulation engine
- [ ] Compare replenishment policies
- [ ] Evaluate experimental results
- [ ] Document research findings

### Frontend
- [ ] Set up React frontend
- [ ] Design dashboard
- [ ] Implement medicine and supplier management screens
- [ ] Implement batch and inventory screens
- [ ] Implement analytics and forecasting visualizations

### Subject Requirements
- [ ] Big Data Analytics: Integrate Hadoop HDFS, MongoDB and Apache Spark
- [ ] Cloud Computing: Deploy MediStock on AWS
- [ ] Advanced ML: Implement and evaluate an advanced ML algorithm
- [ ] R for Data Science: Confirm project requirements

## In Progress
- [ ] Batch Management final review and Git checkpoint

## Done

### Project Setup and Documentation
- [x] Create project directory and initial structure
- [x] Initialize Git repository
- [x] Configure Git identity and .gitignore
- [x] Create initial documentation files
- [x] Create first Git commit
- [x] Create GitHub repository and push initial commit
- [x] Create development log and project board
- [x] Identify subject-specific requirements
- [x] Document initial database design

### Backend Foundation
- [x] Set up Python virtual environment
- [x] Install Flask dependencies
- [x] Install and configure MongoDB Community Server
- [x] Configure MongoDB single-node replica set
- [x] Establish Flask–MongoDB connection
- [x] Implement and test health-check endpoint
- [x] Configure shared MongoDB extension

### Medicine Management
- [x] Implement medicine creation API
- [x] Implement API to retrieve all medicines
- [x] Implement API to retrieve medicine by ID
- [x] Implement medicine update API
- [x] Implement activation and deactivation API
- [x] Add input validation and duplicate-code protection
- [x] Create unique index on medicine_code
- [x] Test medicine API operations
- [x] Verify medicine records in MongoDB

### Supplier Management
- [x] Implement supplier creation API
- [x] Implement API to retrieve all suppliers
- [x] Implement API to retrieve supplier by ID
- [x] Implement supplier update API
- [x] Implement activation and deactivation API
- [x] Create unique index on supplier_code
- [x] Test supplier API operations
- [x] Verify supplier records in MongoDB

### Batch Management and Stock Foundation
- [x] Implement batch creation API
- [x] Implement API to retrieve all batches
- [x] Implement API to retrieve batch by ID
- [x] Validate medicine and supplier references
- [x] Validate batch dates, quantity and unit cost
- [x] Add duplicate batch protection
- [x] Create unique compound batch index
- [x] Implement atomic batch and initial receipt creation
- [x] Create stock transaction collection records
- [x] Add unique partial index for initial receipts
- [x] Test batch validation and retrieval
- [x] Verify batch and stock transaction records
