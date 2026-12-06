
# MediStock — Database Design

## 1. Overview

MediStock uses MongoDB as its operational database. It stores medicine details, supplier information, batch-wise inventory, stock transactions, consumption records, forecasts, replenishment recommendations and simulation results.

Hadoop HDFS and Apache Spark will be used separately for historical data storage and distributed processing as part of the Big Data Analytics implementation.

## 2. Database

**Database name:** `medistock`

## 3. Collections

### 3.1 medicines

Stores master information about medicines.

- `_id`: ObjectId
- `medicine_code`: Unique medicine identifier
- `name`: Medicine name
- `strength`: Medicine strength
- `dosage_form`: Tablet, capsule, syrup, etc.
- `unit`: Stock measurement unit
- `reorder_level`: Minimum stock threshold
- `is_active`: Medicine status

### 3.2 suppliers

Stores supplier information.

- `_id`: ObjectId
- `supplier_code`: Unique supplier identifier
- `name`: Supplier name
- `contact_person`: Contact person
- `phone`: Contact number
- `email`: Email address
- `address`: Supplier address
- `is_active`: Supplier status

### 3.3 batches

Stores medicine inventory at the batch level.

- `_id`: ObjectId
- `medicine_id`: Reference to medicines
- `supplier_id`: Reference to suppliers
- `batch_number`: Manufacturer's batch number
- `manufactured_on`: Manufacturing date
- `expires_on`: Expiry date
- `received_on`: Stock receipt date
- `received_quantity`: Original received quantity
- `available_quantity`: Current available quantity
- `unit_cost`: Cost per unit
- `status`: Batch status

### 3.4 stock_transactions

Maintains an audit trail of inventory movements.

- `_id`: ObjectId
- `medicine_id`: Reference to medicines
- `batch_id`: Reference to batches
- `transaction_type`: Receipt, issue or adjustment
- `quantity`: Transaction quantity
- `quantity_delta`: Signed stock change
- `quantity_before`: Stock before transaction
- `quantity_after`: Stock after transaction
- `occurred_at`: Transaction timestamp
- `reason`: Transaction description

### 3.5 daily_consumption

Stores aggregated daily medicine consumption.

- `_id`: ObjectId
- `medicine_id`: Reference to medicines
- `date`: Consumption date
- `quantity_consumed`: Total daily consumption
- `source`: Source of consumption data

This collection provides historical demand data for forecasting and analysis.

### 3.6 demand_forecasts

Stores generated medicine demand forecasts.

- `_id`: ObjectId
- `medicine_id`: Reference to medicines
- `model_name`: Forecasting model used
- `generated_at`: Forecast generation timestamp
- `forecast_horizon_days`: Forecast period
- `predictions`: Predicted demand values with corresponding dates

### 3.7 replenishment_recommendations

Stores suggested stock replenishment decisions.

- `_id`: ObjectId
- `medicine_id`: Reference to medicines
- `generated_at`: Recommendation timestamp
- `current_stock`: Available stock
- `expected_demand`: Expected demand
- `supplier_lead_time_days`: Supplier delivery time
- `recommended_quantity`: Suggested order quantity
- `policy`: Replenishment strategy used
- `status`: Recommendation status

### 3.8 simulation_runs

Stores inventory simulation experiment results.

- `_id`: ObjectId
- `experiment_name`: Experiment name
- `policy`: Replenishment policy evaluated
- `scenario`: Demand scenario
- `lead_time_days`: Supplier lead time
- `shelf_life_days`: Medicine shelf life
- `random_seed`: Experiment random seed
- `metrics`: Simulation performance metrics
- `created_at`: Experiment timestamp

## 4. Collection Relationships

- One medicine can have multiple batches.
- One supplier can supply multiple batches.
- Each batch belongs to one medicine and is associated with a supplier.
- Stock transactions reference the medicine and batch involved.
- A medicine can have multiple daily consumption records.
- A medicine can have multiple demand forecasts.
- A medicine can have multiple replenishment recommendations.
- Simulation runs store results for different policies and scenarios.

## 5. Inventory Management Rules

1. Stock must be tracked separately for each batch.
2. FEFO (First Expiry, First Out) must determine the order in which eligible batches are issued.
3. Expired batches must not be issued.
4. Stock transactions must maintain an auditable history of inventory changes.
5. Available quantities must remain consistent with recorded transactions.
6. Replenishment calculations must consider available stock, outstanding orders, expected demand, supplier lead time and expiry constraints.

## 6. Indexing and Data Integrity

- `medicine_code` must be unique.
- `supplier_code` must be unique.
- The combination of `medicine_id` and `batch_number` must be unique.
- Frequently queried fields such as medicine references, expiry dates and transaction timestamps should be indexed.
- Stock updates must prevent negative available quantities and maintain transaction consistency.

## 7. Big Data Integration

- **MongoDB:** Operational medicine, supplier, batch and transaction records.
- **Hadoop HDFS:** Historical inventory and medicine-consumption datasets.
- **Apache Spark:** Distributed processing and analysis of historical datasets.

The operational database and Big Data processing pipeline will be integrated without using HDFS for routine inventory transactions.

## 8. Design Status

Initial proposed database design. The schema may be refined during implementation based on actual application requirements.