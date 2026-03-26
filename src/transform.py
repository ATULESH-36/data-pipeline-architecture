class DataTransformation:
    def __init__(self,config):
        self.config=config

    def handle_missing_values(self,data):
        print(" 🔃 Handling missing values in the dataset...")
        
        ## from validation phase we got to know that there are nulls in orders table and  products table.So we will handle those nulls only smartly.
        
        data['products']['product_category_name']=data['products']['product_category_name'].fillna('unknown')
        data['products']['product_name_lenght']=data['products']['product_name_lenght'].fillna(0)
        data['products']['product_description_lenght']=data['products']['product_description_lenght'].fillna(0)
        data['products']['product_photos_qty']=data['products']['product_photos_qty'].fillna(0)
        
        ##For the orders table most of the null values are in the delivery related columns,we should not change those since those could be  necessary business signals.
      
        
    def merge_data(self,data):
        
        print("🔗 creating master dataset by merging all the tables under consideration... ")
        
        df=data['orders']
        
        ##merge customers ,it will hold all the table from orders table and matching records from customers table and if there is no match then it will fill with nulls.
        df=df.merge(data['customers'],on='customer_id',how='left')
        
        ##merge_order_items,this will hold all the records from the df and matching records from order_items table and if there are  any non-matching records then those records will be filled with nulls.
        df=df.merge(data['order_items'],on='order_id',how='left')
        
        ##merge products,this will hold all records from df and matching records from products table if there are any non matching records those will be filled with nulls.
        df=df.merge(data['products'],on='product_id',how='left')
        
        ##merge payments,this will hold all records from df and matching records from payments table if there are any non matching records those will be filled with nulls.
        df=df.merge(data['payments'],on='order_id',how='left')
        
        
        print(f"✅ master data set has bbeen created successfully. master_dataset shape:{df.shape}")
        
        return df
        
            
        
    
        
        
        
        
        
        
##here we do some obvious steps which we ought to perform on our data before using our data for our intended purpose.
## In this stage we handle missing values and remove duplicaes from the dataframe if they exist. 