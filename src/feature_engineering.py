##Feature Engineering ->here we prepare the data for further processing(EDA,modelling,etc).Here we tend to add some more meaningful columns/fewtures to our dataframe which can help us in our intended purpose.
import pandas as pd
class FeatureEngineering:
    def __init__(self,config):
        self.config=config
        
    
    def create_features(self,df):
        print("🔃 creating new features in the dataframe...")
        
        ##total order value is the total amount spent by a customer on a particular order.
        df['total_order_value']=df.groupby('order_id')['payment_value'].transform('sum')
        
        ##total number of orders placed by a customer.
        df['customer_order_count']=df.groupby('customer_id')['order_id'].transform('nunique')
        
        ##customer lifetime value total revennue generted by a customer over their entire relationship with the business.
        df['customer_lifetime_value']=df.groupby('customer_id')['payment_value'].transform('sum')
        
        ##delivery delay
        df['order_delivered_customer_date']=pd.to_datetime(df['order_delivered_customer_date'])
        df['order_estimated_delivery_date']=pd.to_datetime(df['order_estimated_delivery_date'])
        df['delivery_delay']=(df['order_delivered_customer_date']-df['order_estimated_delivery_date']).dt.days
        
        ##order month
        df['order_purchase_timestamp']=pd.to_datetime(df['order_purchase_timestamp'])
        df['order_month']=df['order_purchase_timestamp'].dt.month
        
        