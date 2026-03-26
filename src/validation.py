##data validation is the process of checking, cleaning and verifying data to ensure it is accurate,complete and consistent before it is used or stored.
##main purpose of data validation is to ensure the data is trust-worthy,high quality and suitable for its intended purpose.

##here we check 3 things for now ,first whether my dataframe contains all the required columns or not ,
##secondly whether there are any duplicates in my data frame and thirdly whether there are any null values in my data frame or not.

class DataValidation:
    def __init__(self,config):
        self.config=config
    
    def validate_columns(self,data):
        print("🔃 validating columns in every table in the dataset...")
        
        for table_name,reqd_cols in self.config.REQUIRED_COLUMNS.items():
            df=data[table_name]
            missing_cols=[col for col in reqd_cols if col not in df.columns]
            
            if missing_cols:
                raise ValueError(F"❌  {table_name}:Missing columns:{missing_cols}")
            else:
                print(f"✅ {table_name}:All required columns are present")
                
    def check_duplicates(self,data):
        print("🔃 checking for duplicates in the entire dataset...")
        
        for table_name,df in data.items():
            duplicate_count=df.duplicated().sum()
            if duplicate_count>0:
                print(f"{table_name} has {duplicate_count} duplicate rows")
            else:
                print(f"✅ {table_name} has no duplicate rows")
                
    def check_nulls(self,data):
        print("🔃 checking for the null values in the entire dataset...")
        
        for table_name,df in data.items():
            nulls=df.isnull().sum()
            null_count=df.isnull().sum().sum()    
            if null_count>0:            
                print(f"{table_name} has {null_count} null values.Here is the split of null values across columns:\n", nulls)

    ##here we are checking whether every customer_id in the orders table exist in the customers table or not.
    def validate_keys(self,data):
        print("🔗 validating primary and foreign keys...")   
        customers=data['customers']
        orders=data['orders']
        missing_customers=orders[~orders['customer_id'].isin(customers['customer_id'])]     
        
        if(len(missing_customers)>0):
           raise ValueError(f"some orders have invalid customer_id.")
       
        print("✔️ all customers are valid.")
             