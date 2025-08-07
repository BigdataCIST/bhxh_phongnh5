import requests
from glob import glob
from tqdm import tqdm
import pandas as pd


def extract_data(input_file: str, output_file:str):
  url = "https://apithamdinhstc.vcntt.tech/extract"

  payload = {}
  files=[
    ('pdf_file',('BR-VT.pdf',open(input_file,'rb'),'application/pdf'))
  ]
  headers = {}

  response = requests.request("POST", url, headers=headers, data=payload, files=files)

  if response.status_code == 200:
      result = response.json()["result"]
      df = pd.DataFrame(result)
      df.to_excel(output_file, index=False)

def run():
   for input_file in tqdm(glob("data/*"), desc="Processing"):
      output_file = 'output/' + input_file.split('\\')[-1].replace('.pdf', '.xlsx')
      extract_data(input_file, output_file)

if __name__ == '__main__':      
  run()