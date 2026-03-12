from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.snowflake.hooks.snowflake import SnowflakeHook
from airflow.operators.python import PythonOperator
from datetime import datetime
import config

with DAG (
    dag_id='airline_stage_3',
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
) as dag:
    
    # Traffic
    load_dm_traffic = SQLExecuteQueryOperator(
        task_id='load_dm_traffic',
        conn_id=config.snow_conn,
        sql=f"CALL {config.database}.{config.schema_dm}.LOAD_REPORT_AIRPORT_TRAFFIC_PROC();",
        autocommit=True       
    )
    # Demo
    load_dm_demo = SQLExecuteQueryOperator(
        task_id='load_dm_demo',
        conn_id=config.snow_conn,
        sql=f"CALL {config.database}.{config.schema_dm}.LOAD_REPORT_PASSENGER_DEMO_PROC();",
        autocommit=True
    )


    [load_dm_traffic, load_dm_demo]