class config:
    ##first of all I am deciding  on which tables and which columns of the tables to use from my dataset.Selected tables will be used for further data processing and analysis.
    CUSTOMERS_PATH='D:/Data_Science/data_pipeline/data/raw/olist_customers_dataset.csv'
    ORDERS_PATH='D:/Data_Science/data_pipeline/data/raw/olist_orders_dataset.csv'
    ORDER_ITEMS_PATH='D:/Data_Science/data_pipeline/data/raw/olist_order_items_dataset.csv'
    PRODUCTS_PATH='D:/Data_Science/data_pipeline/data/raw/olist_products_dataset.csv'
    PAYMENTS_PATH='D:/Data_Science/data_pipeline/data/raw/olist_order_payments_dataset.csv'
    
    ##I want my processed data and analysis summary to be present in a specific location for easy access and organisation
    PROCESSED_DATA_PATH='D:/Data_Science/data_pipeline/data/processed/processed_data.csv'
    SUMMARY_REPORT_PATH='D:/Data_Science/data_pipeline/data/processed/summary_report.csv'

    ##Now I am deciding on the  necessary attributes from each table  that I need mandatorily in my dataset.
    REQUIRED_COLUMNS={
        'customers':['customer_id','customer_city'],
        'orders':['order_id','customer_id','order_purchase_timestamp'],
        'order_items':['order_id','product_id','price'],
        'products':['product_id', 'product_category_name'],
        'payments':['order_id','payment_value'],
        }
    
    ##now making the pipeline behaviour configurable
    DROP_DUPLICATES=True
    FILL_MISSING_METHOD='ffill'
    
    
    
    
    ##config file help us to keep the code clean and maintainable.
    # It  allows us to easily change the behaviour of our data pipeline by  configuring the parameters in one place without changing the entire code base.