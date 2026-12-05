import os
BASE_DIR=os.path.dirname(os.path.abspath(__file__))
csv_file=os.path.join(BASE_DIR,'raw_data')
os.makedirs(csv_file,exist_ok=True)
project_id='my-project-17182-514115'
dataset_name='Bronze_FAOSTAT_Agriculture_Data'
