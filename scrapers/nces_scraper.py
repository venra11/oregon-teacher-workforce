import pandas as pd
import psycopg2
from sqlalchemy import create_engine
import requests
import zipfile
import os
from config import DATABASE_URL, NCES_URLS

def download_and_extract(url, filename):
    print(f'Downloading {filename}...')
    response = requests.get(url)
    with open(f'{filename}.zip', 'wb') as f:
        f.write(response.content)
    
    with zipfile.ZipFile(f'{filename}.zip', 'r') as zip_ref:
        zip_ref.extractall(filename)
    print(f'Extracted {filename}')
    return filename

def process_oregon_data(df):
    # Filter for Oregon
    oregon_df = df[df['STABR'] == 'OR'] if 'STABR' in df.columns else df
    return oregon_df

def main():
    engine = create_engine(DATABASE_URL)
    
    # Download schools data
    folder = download_and_extract(NCES_URLS['schools'], 'schools_data')
    
    # Find CSV file
    csv_file = [f for f in os.listdir(folder) if f.endswith('.csv')][0]
    df = pd.read_csv(f'{folder}/{csv_file}', encoding='latin-1', low_memory=False)
    
    # Filter Oregon
    oregon_df = process_oregon_data(df)
    print(f'Found {len(oregon_df)} Oregon schools')
    
    # Save to database
    oregon_df.to_sql('schools_raw', engine, if_exists='replace', index=False)
    print('Data saved to database')

if __name__ == '__main__':
    main()
