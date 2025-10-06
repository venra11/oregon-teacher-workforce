# Railway PostgreSQL Configuration
DATABASE_URL = 'postgresql://postgres:tQjQVKZYrKGJTKlbBGlsmdMhPppMRznZ@maglev.proxy.rlwy.net:13775/railway'

# Individual components for flexibility
DB_CONFIG = {
    'host': 'maglev.proxy.rlwy.net',
    'port': 13775,
    'database': 'railway',
    'user': 'postgres',
    'password': 'tQjQVKZYrKGJTKlbBGlsmdMhPppMRznZ'
}

# Data source URLs
NCES_URLS = {
    'schools': 'https://nces.ed.gov/ccd/data/zip/ccd_sch_029_2223_w_1a_071024.zip',
    'staff': 'https://nces.ed.gov/ccd/data/zip/ccd_sch_059_2223_w_1a_071024.zip',
    'districts': 'https://nces.ed.gov/ccd/data/zip/ccd_lea_029_2223_w_1a_071024.zip'
}
