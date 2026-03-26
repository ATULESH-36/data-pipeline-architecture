##entry gate of our pipeline.
import pandas as pd

class DataIngestion:
    def __init__(self,config):
        self.config=config
    
    def read_all_data(self):
       try:   
           print(" 🔃 Loading all data from csv files...")   
           data={}
           data['customers']=pd.read_csv(self.config.CUSTOMERS_PATH)
           data['orders']=pd.read_csv(self.config.ORDERS_PATH)
           data['order_items']=pd.read_csv(self.config.ORDER_ITEMS_PATH)
           data['products']=pd.read_csv(self.config.PRODUCTS_PATH)  
           data['payments']=pd.read_csv(self.config.PAYMENTS_PATH)   
           for name,df in data.items():
               print(f"✅ {name} data loaded successfully with shape {df.shape}")
           return data      
       except FileNotFoundError as e:
           print("❌ ERROR:One or more Files not found at the specified locations")
           raise  
       except Exception as e:
           print(f"An unexpected error occurred while loading data:{str(e)}")
           raise
        
        
##without raise the exception will be caught and the program will continue but may crash weirdly.
# So we want that when we encounter an exception we terminate the execution of the program safely,
# so we use raise for this purpose.Error message is printed and then the exception is raised to stop the execution of the program.