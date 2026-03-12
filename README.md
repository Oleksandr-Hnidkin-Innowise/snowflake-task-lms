# Data Pipeline (Snowflake, Airflow)
## Design of DWH,  design of ELT/ETL pipeline
Creation of small DWH with several layer, which will be based on input data and creatine ETL pipeline of processing data into target layer using AIrflow

## 1. Create a main pipeline (1 Stage -> 2 Stage ->  3 Stage), which should be based on procedures, streams and orchestrated by Airflow
### DAG 1: STG
![alt text](img/image.png)
### DAG 2: CORE
![alt text](img/image-1.png)
### DAG 3: DM
![alt text](img/image-2.png)

## 2. Create a logging process, which will log the number of affected rows(insert, update) into a separate audit table.
### Audit table
![alt text](img/image-3.png)

## 3. Write 2 DDL and 2 DML queries using time-travel feature of Snowflake
### DDL
```
-- 1:
DROP TABLE AIRLINE_DWH.DM.REPORT_AIRPORT_TRAFFIC;
UNDROP TABLE AIRLINE_DWH.DM.REPORT_AIRPORT_TRAFFIC;

-- 2:
CREATE TABLE AIRLINE_DWH.CORE.DIM_PASSENGERS_SNAPSHOT 
CLONE AIRLINE_DWH.CORE.DIM_PASSENGERS AT(OFFSET => -86400);
```
### DML
```
-- 1:
SELECT COUNT(*) FROM AIRLINE_DWH.CORE.FCT_FLIGHTS AT(OFFSET => -960*10);

-- 2:
SELECT * FROM AIRLINE_DWH.CORE.DIM_PASSENGERS BEFORE(STATEMENT => 'xxx');
```

## 4. Create Secure View for any fact table and attach Row Level Security policy 
### Secure View
![alt text](img/image-4.png)
### Row Level Security (only 'Canada') and Masking (Name is ***)
```
SELECT * FROM AIRLINE_DWH.CORE.VW_SECURE_FCT_FLIGHTS LIMIT 10;
```
Role ACCOUNTADMIN:
![alt text](img/image-5.png)
Role PUBLIC:
![alt text](img/image-6.png)

## 5. Connect any BI tool with Snowflake and create 1 simple report 
### Power BI Dashboard
![alt text](img/image-7.png)