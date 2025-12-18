from datetime import datetime
from airflow.sdk import DAG
from airflow.providers.standard.operators.python import PythonOperator

def hello_world():
    print("Hello from MCP + Airflow!")

with DAG(
    dag_id="mcp_demo_dag",
    start_date=datetime(2024, 1, 1),
    schedule="@daily",
    catchup=False,
) as dag:
    
    task_hello = PythonOperator(
        task_id="hello_task",
        python_callable=hello_world,
    )
