from airflow import DAG
from airflow.providers.common.sql.operators.sql import SQLExecuteQueryOperator
from airflow.providers.snowflake.hooks.snowflake import SnowflakeHook
from airflow.operators.python import PythonOperator
from datetime import datetime
import config

with DAG (
    dag_id='airline_stage_2',
    start_date=datetime(2026, 1, 1),
    schedule=None,
    catchup=False
) as dag:
    
    # Airports
    load_airpt = SQLExecuteQueryOperator(
        task_id='call_load_airpt_procedure',
        conn_id=config.snow_conn,
        sql=f"CALL {config.database}.{config.schema_core}.LOAD_DIM_AIRPORTS_PROC();",
        autocommit=True
    )

    # Countries
    load_cntrs = SQLExecuteQueryOperator(
        task_id='call_load_cntrs_procedure',
        conn_id=config.snow_conn,
        sql=f"CALL {config.database}.{config.schema_core}.LOAD_DIM_COUNTRIES_PROC();",
        autocommit=True
    )

    # Passengers
    load_psng =SQLExecuteQueryOperator(
        task_id='call_load_psng_procedure',
        conn_id=config.snow_conn,
        sql=f"CALL {config.database}.{config.schema_core}.LOAD_DIM_PASSENGERS_PROC();",
        autocommit=True
    )

    # Flights
    load_flights = SQLExecuteQueryOperator(
        task_id='call_load_flights_procedure',
        conn_id=config.snow_conn,
        sql=f"CALL {config.database}.{config.schema_core}.LOAD_FCT_FLIGHTS_PROC();",
        autocommit=True
    )

    [load_psng, load_airpt, load_cntrs] >> load_flights