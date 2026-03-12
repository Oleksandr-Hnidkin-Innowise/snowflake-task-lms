from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.snowflake.hooks.snowflake import SnowflakeHook
from airflow.operators.python import PythonOperator
from datetime import datetime
import config

def upload_file_to_stage():
    hook = SnowflakeHook(snowflake_conn_id=config.snow_conn)
    hook.run(f"PUT file:///opt/airflow/data_in/airline_data.csv @{config.database}.{config.schema_stg}.{config.stage} AUTO_COMPRESS=TRUE;")

with DAG(
    dag_id='airline_stage_1',
    start_date=datetime(2026, 1, 1),
    schedule=None, 
    catchup=False
) as dag:
    
    upload_to_stage = PythonOperator(
        task_id='upload_csv_to_snowflake_stage',
        python_callable=upload_file_to_stage
    )

    call_load_procedure = SQLExecuteQueryOperator(
        task_id='call_load_procedure',
        conn_id=config.snow_conn,
        sql=f"CALL {config.database}.{config.schema_stg}.LOAD_RAW_FLIGHTS_PROC();",
        autocommit=True
    )

    upload_to_stage >> call_load_procedure